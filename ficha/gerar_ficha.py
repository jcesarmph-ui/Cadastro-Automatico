"""Gera a ficha RQ-066 (Cadastro Técnico do Produto) em PDF a partir de itens da aba
Bobina Filha da lista MG. Só LÊ a planilha (trabalha numa cópia temporária).

Uso:
  python ficha/gerar_ficha.py --quem Julio --dados respostas.json ITEM [ITEM...]
  python ficha/gerar_ficha.py --sugerir ITEM          # mostra o que o programa deduz (JSON), sem gerar

ITEM = N.No da planilha (63-011, 99-1221) ou Nº do cliente (BLK000087).
respostas.json = {"63-011": {"novo": true, "aparencia": false, "seguranca": false,
                  "certificado": false, "processo_principal": "CT-01",
                  "processo_alternativo": "CT-04", "palete": "50-63-0011"}}
Qualquer campo calculado pode ser trocado pelo JSON (especificacao, norma, ncm,
acabamento, camada, outras...).
"""
import argparse
import datetime
import glob
import json
import os
import re
import shutil
import sys
import tempfile

import xlrd

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENG = r"\\servidor\Empresa\ENGENHARIA"
PLANILHA_REDE = ENG + r"\Códigos - Clientes e Empresa\MG\Lista de Numeração Bobina Mãe e Filha - MG.xls"
PALETES = ENG + r"\Desenhos de paletes"
MODELO = os.path.join(RAIZ, "Cadastro técnico do produto rev 2.xlsx")
SAIDA = os.path.join(RAIZ, "dados", "fichas_geradas")

# Colunas da aba Bobina Filha (0 = A)
COL = dict(cod=0, nno=1, esp=2, esp_sup=3, esp_inf=4, larg=7, larg_sup=8, larg_inf=9,
           tipo=12, comp=13, comp_sup=14, comp_inf=15, mae=18, material=19, cliente=25,
           peso_rolo=26, peso_palete_max=27, d_int=28, d_ext_min=29, d_ext_max=30)


# ---------------------------------------------------------------- formatação
def num(v):
    """Número no jeito brasileiro (1,5 / 2242 / 0); '-' ou vazio vira ''."""
    if isinstance(v, (int, float)):
        v = round(float(v), 3)
        return f"{v:.3f}".rstrip("0").rstrip(".").replace(".", ",")
    return ""


def texto(v):
    """Texto da célula; número inteiro da planilha (111403023.0) vira 111403023."""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).strip()


def so_numero(v):
    return isinstance(v, (int, float))


# ---------------------------------------------------------------- planilha
def ler_itens(caminho, chaves):
    livro = xlrd.open_workbook(caminho)
    aba = next(s for s in livro.sheets() if "Filha" in s.name)
    achados = {}
    for r in range(1, aba.nrows):
        v = aba.row_values(r)
        for chave in (str(v[COL["nno"]]).strip(), texto(v[COL["cod"]])):
            if chave in chaves:
                achados[chave] = v
    return achados


# ---------------------------------------------------------------- regras do usuário
def eh_zincado(material):
    m = str(material).upper()
    return any(t in m for t in ("ZC", "GI", "GA", "ZM", "ZN", "Z100", "Z275", "ZINC"))


def camada_zinco(material):
    m = re.search(r"Z\s?(\d{2,3})", str(material).upper())
    return m.group(1) if m else ""


def acabamento_sugerido(material):
    """GI/GA/ZM/ZN vem da descrição; sem zinco assume FF (o Claude confirma com o usuário)."""
    m = str(material).upper()
    if "GA" in m.split() or m.endswith(" GA"):
        return "GA"
    for sigla in ("ZM", "ZN"):
        if sigla in m:
            return sigla
    return "GI" if eh_zincado(material) else "FF"


def norma_sugerida(material):
    if eh_zincado(material):
        return "NBR 7008-2; NBR 7013"
    if "5915" in str(material):
        return "NBR 5915-2; NBR 11888"
    return "J403; 11888"


def ncm_sugerido(material, largura, acab):
    """Regra do arquivo 'Codigos NCM.txt' (Engenharia). Conferir com o usuário."""
    larg = largura if so_numero(largura) else 0
    if eh_zincado(material):
        return "72109000" if larg >= 600 else "72125090"
    if acab == "FQ":
        return "72089000" if larg >= 600 else "72119090"
    return "72099000" if larg >= 600 else "72119090"


def especificacao_sugerida(v, acab):
    tipo = str(v[COL["tipo"]]).strip().capitalize()
    mat = str(v[COL["material"]]).strip()
    dims = " x ".join(m for m in (num(v[COL["esp"]]), num(v[COL["larg"]]), num(v[COL["comp"]])) if m)
    if eh_zincado(mat):
        mat = re.sub(r"^(GI|GA|ZM|ZN)\s*-\s*", "", mat)     # a sigla já vai como acabamento
        return f"{tipo} {acab} {norma_sugerida(mat).split(';')[0]} {mat} - {dims} mm"
    return f"{tipo} {acab} J403 {mat} - {dims} mm"


def palete_sugerido(nno):
    m = re.match(r"^(\d{2})-(\d+)$", str(nno))
    return f"50-{m.group(1)}-{m.group(2).zfill(4)}" if m else ""


def achar_palete(codigo):
    """Acha o desenho do palete (50-xx-xxxx) na pasta da Engenharia e lê peso e material."""
    if not codigo:
        return None
    arqs = [f for f in glob.glob(PALETES + r"\*\*.pdf") if "OBSOLETO" not in f.upper()
            and os.path.basename(f).startswith(codigo)]
    if not arqs:
        return None
    arq = sorted(arqs)[-1]               # revisão mais alta (rev B > sem rev)
    import pymupdf
    pg = pymupdf.open(arq)[0]
    palavras = pg.get_text("words")      # (x0, y0, x1, y1, texto, ...)
    # Peso calculado: número logo abaixo do código grande (50-xx-xxxx) da legenda do desenho
    cod = [w for w in palavras if re.fullmatch(r"50.\d\d.\d+", w[4])]
    peso = ""
    if cod:
        c = max(cod, key=lambda w: w[2] - w[0])
        abaixo = [w for w in palavras if w[1] >= c[3] - 1 and w[0] >= c[0] - 10
                  and re.fullmatch(r"[\d.,]+", w[4])]
        if abaixo:
            peso = min(abaixo, key=lambda w: w[1])[4]
    return {"arquivo": arq, "peso": peso}


def sugerir(v):
    mat = str(v[COL["material"]]).strip()
    acab = acabamento_sugerido(mat)
    nno = str(v[COL["nno"]]).strip()
    return {
        "nno": nno, "cod_cliente": texto(v[COL["cod"]]), "cliente": v[COL["cliente"]],
        "material_planilha": mat, "acabamento": acab,
        "especificacao": especificacao_sugerida(v, acab),
        "norma": norma_sugerida(mat),
        "ncm": ncm_sugerido(mat, v[COL["larg"]], acab),
        "zincado": eh_zincado(mat), "camada": camada_zinco(mat),
        "palete": palete_sugerido(nno),
    }


# ---------------------------------------------------------------- preenchimento (Excel)
class _Celula:
    def __init__(self, c):
        self.c = c

    def set(self, valor, preto_antes=0, preto_depois=0):
        """Grava o texto em VERMELHO (tudo o que o programa preenche); o rótulo fixo que
        vem junto (ex.: 'Cliente: ' antes, ' Sim' depois) volta para preto."""
        self.c.NumberFormat = "@"          # sempre texto: o Excel não reinterpreta data/número
        texto = str(valor)
        self.c.Value = texto
        if not texto:
            return
        self.c.Font.Color = 255            # vermelho (BGR)
        if preto_antes:
            self._trecho(1, preto_antes).Font.Color = 0
        if preto_depois:
            self._trecho(len(texto) - preto_depois + 1, preto_depois).Font.Color = 0

    def _trecho(self, inicio, tamanho):
        """Characters(inicio, tamanho) do Excel (o win32com não chama direto)."""
        import pythoncom
        import win32com.client
        id_ = self.c._oleobj_.GetIDsOfNames("Characters")
        id_ = id_[0] if isinstance(id_, tuple) else id_
        r = self.c._oleobj_.Invoke(id_, 0, pythoncom.DISPATCH_PROPERTYGET, 1, inicio, tamanho)
        return win32com.client.Dispatch(r)


def nome_do_arquivo(r):
    """Cliente_N.No (e _Nº do cliente só quando for diferente do N.No)."""
    cliente = re.sub(r'[\\/:*?"<>|]', "", str(r["cliente"])).strip()
    partes = [cliente, str(r["nno"])]
    if str(r["cod_cliente"]) != str(r["nno"]):
        partes.append(str(r["cod_cliente"]))
    return "_".join(partes) + ".pdf"


NORMAS_YAML = r"C:\Users\usuario\Projetos\Classificação_Automática\dados\normas"
QUIMICA_CELULA = {"C": "A", "Mn": "D", "P": "G", "S": "J", "Al": "M", "Ni": "P", "Ti": "S",
                  "V": "V", "Nb": "Y", "Cr": "AB", "B": "AE"}       # coluna de cada elemento


def valores_da_norma(arquivo, grau, espessura):
    """Limites da norma para o grau e a espessura (base da Classificação Automática,
    já conferida pelo usuário): {'C': {'max': 0.1}, ..., 'LR': {...}, 'AL_LO50': {...}}."""
    import yaml
    dados = yaml.safe_load(open(os.path.join(NORMAS_YAML, arquivo), encoding="utf-8"))
    g = next(x for x in dados["graus"] if x["sigla"] == grau)
    lim = {k: dict(v) for k, v in g["limites"].items()}
    for aj in dados.get("ajustes", []):
        if aj.get("graus") and grau not in aj["graus"]:
            continue
        q = aj["quando"]
        ok = True
        if "min" in q:
            ok &= espessura >= q["min"] if q.get("min_inclusivo", True) else espessura > q["min"]
        if "max" in q:
            ok &= espessura <= q["max"] if q.get("max_inclusivo", True) else espessura < q["max"]
        if not ok:
            continue
        for chave, ef in aj.get("efeito", {}).items():
            for lado, delta in ef.items():
                if chave in lim and lado in lim[chave]:
                    lim[chave][lado] += delta
        for chave in aj.get("remover", []):
            lim.pop(chave, None)
    return lim


def fmt_limite(chave, valor):
    """0.1 -> '0,10' (P e S com 3 casas, como na norma); inteiros sem casas."""
    if float(valor).is_integer():
        return str(int(valor))
    casas = 3 if chave in ("P", "S") else 2
    return f"{valor:.{casas}f}".replace(".", ",")


def marca(sim):
    return "( X )" if sim else "(      )"


def preencher(ws, v, quem, r):
    def put(ref, valor, rotulo=0, rotulo_depois=0):
        _Celula(ws.Range(ref)).set(valor, rotulo, rotulo_depois)

    hoje = datetime.date.today().strftime("%d/%m/%y")
    zinc = r["zincado"]
    put("AC1", r["nno"])
    put("A3", f"Cliente: {r['cliente']}", len("Cliente: "))
    put("L3", f"Nº Produto: {r['cod_cliente']}", len("Nº Produto: "))
    put("V3", f"Data do Cadastro:\n{hoje}", len("Data do Cadastro:\n"))
    if r.get("novo") is not None:
        put("AF3", marca(r["novo"]))
        put("AF4", marca(not r["novo"]))
    revisao = bool(r.get("revisao"))
    revisados = r.get("revisado", [])         # ex.: ["DESCRIÇÃO", "NORMA", "QUÍMICA", "MECÂNICA"]
    nova = "REVISÃO NOVA - " if revisao else ""
    put("A5", f"{nova}Especificação: {r['especificacao']}", len(f"{nova}Especificação: "))

    def escrever_valores():
        """Química e mecânica da norma (r['valores']) + dureza e outras informadas à mão."""
        val = r.get("valores") or {}
        for elem, col in QUIMICA_CELULA.items():
            if elem in val:
                if "min" in val[elem]:
                    put(f"{col}24", fmt_limite(elem, val[elem]["min"]))
                if "max" in val[elem]:
                    put(f"{col}26", fmt_limite(elem, val[elem]["max"]))
        for chave, linha, unid in (("LR", 29, "MPa"), ("LE", 30, "MPa"), ("AL_LO50", 31, "%")):
            if chave in val:
                if "min" in val[chave]:
                    put(f"L{linha}", f"{fmt_limite(chave, val[chave]['min'])} {unid}")
                if "max" in val[chave]:
                    put(f"V{linha}", f"{fmt_limite(chave, val[chave]['max'])} {unid}")
        for linha, nome in ((29, "resistencia"), (30, "escoamento"), (31, "alongamento"),
                            (32, "embutimento"), (33, "dureza")):
            if r.get(f"{nome}_min") not in (None, ""):
                put(f"L{linha}", r[f"{nome}_min"])
            if r.get(f"{nome}_max") not in (None, ""):
                put(f"V{linha}", r[f"{nome}_max"])
        if revisao and val:
            for ref, tit in (("A21", "Composição Química (%)"), ("A28", "Características Mecânicas")):
                t = f"{tit} - REVISÃO NOVA:"
                put(ref, t, len(t))

    if revisao:
        # REVISÃO: identificação + só o que mudou (valor NOVO no campo de sempre, valor ANTIGO
        # na linha fixa "REVISÃO ANTIGA") + a seção de produtos revisados
        if "NORMA" in revisados:
            t = f"REVISÃO NOVA - Norma Aplicada: {r['norma']}"
            put("A7", t, len("REVISÃO NOVA - Norma Aplicada: "))
        escrever_valores()
        if revisados:
            t = "SOMENTE PARA PRODUTOS REVISADOS  |  REVISADO: " + ", ".join(revisados)
            put("A53", t, len("SOMENTE PARA PRODUTOS REVISADOS"))
            ws.Range("A53").Font.Size = 9
        if r.get("antigo"):
            faixa = ws.Range("A56:AH56")
            faixa.Merge()
            faixa.WrapText = True
            faixa.VerticalAlignment = -4108
            faixa.HorizontalAlignment = -4131
            faixa.Borders.LineStyle = 1
            ws.Rows(56).RowHeight = 26
            put("A56", "REVISÃO ANTIGA - " + " | ".join(r["antigo"]), len("REVISÃO ANTIGA - "))
        if r.get("estoque") is not None:
            put("K54", f"Sim  {marca(r['estoque'])}", len("Sim  "))
            put("O54", f"Não  {marca(not r['estoque'])}", len("Não  "))
        put("E58", quem)
        put("M58", hoje)
        return
    put("A7", f"Norma Aplicada: {r['norma']}", len("Norma Aplicada: "))
    # Sim/Não — o usuário só diz X; sem resposta fica em branco
    for sim_ref, nao_ref, chave, rot_sim, rot_nao in (
            ("H9", "L9", "aparencia", "Sim", "Não"), ("W9", "AA9", "seguranca", "Sim", "Não")):
        if r.get(chave) is not None:
            put(sim_ref, f"{marca(r[chave])} {rot_sim}", 0, len(rot_sim) + 1)
            put(nao_ref, f"{marca(not r[chave])} {rot_nao}", 0, len(rot_nao) + 1)
    if r.get("certificado") is not None:
        put("T11", marca(r["certificado"]))
        put("AC11", marca(not r["certificado"]))
    put("L10", r["ncm"])

    # Dimensões: nominal da planilha; Mín./Máx. = TOLERÂNCIAS (inf/sup), não os limites
    for lin, nom, inf, sup in ((14, "esp", "esp_inf", "esp_sup"), (15, "larg", "larg_inf", "larg_sup"),
                               (16, "comp", "comp_inf", "comp_sup")):
        if num(v[COL[nom]]):
            put(f"J{lin}", num(v[COL[nom]]))
            put(f"S{lin}", num(v[COL[inf]]))
            put(f"AB{lin}", num(v[COL[sup]]))
    put("J17", num(v[COL["d_int"]]))
    put("J18", num(v[COL["d_ext_max"]]))
    rolo = str(r.get("especificacao", "")).startswith("Rolo")   # rolo não tem palete nem tolerância de Ø
    if rolo:
        put("S18", num(v[COL["d_ext_min"]]))
    else:
        put("S18", num(v[COL["d_ext_min"]]) or 1150)   # regra do usuário (2026-12-10): chapa → Ø ext. mín. 1150, sem máx.
        put("S17", 10)                                  # Ø int.: tolerância ± 10 (chapa)
        put("AB17", 10)
    put("J19", num(v[COL["peso_rolo"]]))

    escrever_valores()

    # Acabamento e camada (zincado: Z100/Z275; sem zinco: FF/FQ)
    put("J36", r.get("acabamento_superficie") or (f"Z{r['camada']}" if zinc and r["camada"] else r["acabamento"]))
    if zinc and r["camada"]:
        put("O39", r["camada"])
    if r.get("outras"):
        put("A41", f"Outras Características: {r['outras']}", len("Outras Características: "))

    # Embalagem: só código interno e peso do palete (o resto fica em branco)
    put("G46", "Madeira")                     # regra do usuário: palete sempre de madeira (rolo também)
    put("K48", num(v[COL["peso_palete_max"]]))  # Peso máximo por palete: da planilha, se preenchido
    if not rolo:                              # rolo: sem código nem peso do palete (2026-12-10)
        put("AE46", r.get("palete", ""))
        put("AE47", r.get("palete_peso", ""))
    put("J47", "PLASTICO")                    # proteção da embalagem sempre plástico
    put("A50", f"Matéria prima aplicada: {v[COL['mae']]}", len("Matéria prima aplicada: "))
    put("A51", f"Processo de fabricação principal: {r.get('processo_principal', '')}", len("Processo de fabricação principal: "))
    put("A52", f"Processo de fabricação alternativo: {r.get('processo_alternativo', '')}", len("Processo de fabricação alternativo: "))
    put("E58", quem)
    put("M58", hoje)


DIRETOR = "Fernando"          # quem aprova: o nome aparece na ficha quando ele clica


def campos_de_aprovacao(pdf):
    """Quadradinho de aprovar (trava depois de marcado) + nome do diretor + data automática."""
    import pymupdf
    d = pymupdf.open(pdf)
    pg = d[0]
    ap = pg.search_for("Aprovado")
    dt = pg.search_for("Data")
    if not ap or len(dt) < 2:
        d.close()
        return False
    ap, d2 = ap[-1], dt[-1]
    caixa = pymupdf.Rect(ap.x1 + 8, ap.y0 - 3, ap.x1 + 24, ap.y0 + 13)
    pg.draw_rect(caixa, color=(0, 0.4, 0), width=1.2)
    # Quadradinho; ao clicar o script do PDF trava (readonly) para ninguém tirar o ✔
    c = pymupdf.Widget()
    c.field_type = pymupdf.PDF_WIDGET_TYPE_CHECKBOX
    c.field_name = "aprovado"
    c.field_value = "Off"
    c.rect = caixa
    c.border_width = 1.2
    c.text_color = (0, 0.4, 0)
    # Ao clicar (Adobe Reader): escreve o nome do diretor e a data de hoje e trava o quadrado.
    c.script = ('var n=this.getField("aprovado_por"); n.value="' + DIRETOR + '"; n.textColor=color.black; '
                'var d=this.getField("data_aprovacao"); d.value=util.printd("dd/mm/yy", new Date()); '
                'event.target.readonly=true;')
    pg.add_widget(c)
    n = pymupdf.Widget()
    n.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
    n.field_name = "aprovado_por"
    n.field_value = "clique"
    n.field_flags = pymupdf.PDF_FIELD_IS_READ_ONLY
    n.rect = pymupdf.Rect(caixa.x1 + 4, caixa.y0 - 1, d2.x0 - 4, caixa.y1 + 1)
    n.text_fontsize = 9
    n.text_color = (0.45, 0.45, 0.45)
    pg.add_widget(n)
    t = pymupdf.Widget()
    t.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
    t.field_name = "data_aprovacao"
    t.field_flags = pymupdf.PDF_FIELD_IS_READ_ONLY
    t.rect = pymupdf.Rect(d2.x1 + 6, ap.y0 - 6, 563, ap.y1 + 6)
    t.text_fontsize = 11
    pg.add_widget(t)
    d.saveIncr()
    d.close()
    return True


def main():
    p = argparse.ArgumentParser()
    p.add_argument("itens", nargs="+")
    p.add_argument("--quem", default="")
    p.add_argument("--dados", help="JSON com as respostas por item")
    p.add_argument("--sugerir", action="store_true", help="só mostra o que foi deduzido")
    p.add_argument("--planilha", default=PLANILHA_REDE)
    p.add_argument("--saida", default=SAIDA, help="pasta onde salvar os PDFs")
    a = p.parse_args()
    respostas = json.load(open(a.dados, encoding="utf-8")) if a.dados else {}
    tmp = tempfile.mkdtemp()
    try:
        lista = os.path.join(tmp, "lista.xls")
        shutil.copy(a.planilha, lista)             # só leitura: trabalha numa cópia
        achados = ler_itens(lista, set(a.itens))
        faltam = [c for c in a.itens if c not in achados]
        if faltam:
            print("NÃO ACHEI na planilha:", ", ".join(faltam))
        if a.sugerir:
            for v in achados.values():
                s = sugerir(v)
                pal = achar_palete(s["palete"])
                s["palete_achado"] = pal
                print(json.dumps(s, ensure_ascii=False, indent=1))
            return 1 if faltam else 0
        if not a.quem:
            sys.exit("Faltou --quem (nome de quem está registrando).")
        os.makedirs(a.saida, exist_ok=True)
        import win32com.client
        excel = win32com.client.DispatchEx("Excel.Application")
        excel.DisplayAlerts = False
        excel.Visible = False
        try:
            for chave, v in achados.items():
                r = sugerir(v)
                r.update(respostas.get(chave, {}))
                if r.get("norma_yaml"):               # química e mecânica vindas da norma
                    r["valores"] = valores_da_norma(r["norma_yaml"], r["grau"], v[COL["esp"]])
                if r.get("palete") and not r.get("palete_peso"):
                    pal = achar_palete(r["palete"])
                    r["palete_peso"] = pal["peso"] if pal else ""
                modelo = os.path.join(tmp, "modelo.xlsx")
                shutil.copy(MODELO, modelo)
                livro = excel.Workbooks.Open(modelo)
                preencher(livro.Worksheets(1), v, a.quem, r)
                destino = os.path.join(a.saida, nome_do_arquivo(r))
                try:
                    livro.ExportAsFixedFormat(0, destino)
                except Exception:
                    livro.Close(False)
                    print("NÃO SALVOU (o PDF está aberto em outro programa? feche e rode de novo):", destino)
                    faltam.append(chave)
                    continue
                livro.Close(False)
                campos_de_aprovacao(destino)
                print("OK", destino)
        finally:
            excel.Quit()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return 1 if faltam else 0


if __name__ == "__main__":
    codigo = main()
    # Soltar o Excel (COM) da memória travava ~60 s depois de tudo pronto: sai direto.
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(codigo)
