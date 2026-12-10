"""Confere as fichas que voltaram do diretor: quais foram assinadas e em que data.

Uso: python ficha/conferir_assinadas.py PASTA_COM_OS_PDFS_DEVOLVIDOS
Compara cada PDF com o original gerado (dados/fichas_geradas/) e lê o campo de data.
Só informa; não move nem apaga nada.
"""
import glob
import hashlib
import os
import sys

import pymupdf

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGINAIS = os.path.join(RAIZ, "dados", "fichas_geradas")


def hash_de(caminho):
    return hashlib.sha256(open(caminho, "rb").read()).hexdigest()


def situacao(pdf):
    nome = os.path.basename(pdf)
    original = os.path.join(ORIGINAIS, nome)
    doc = pymupdf.open(pdf)
    pg = doc[0]
    data, assinou = "", False
    for w in pg.widgets():
        if w.field_name == "data_aprovacao":
            data = (w.field_value or "").strip()
        if w.field_name == "aprovado" and str(w.field_value).lower() not in ("off", "", "false", "none"):
            assinou = True
    desenhos = len(pg.get_drawings()) + len(pg.get_images()) + len(list(pg.annots()))
    doc.close()
    igual = os.path.exists(original) and hash_de(original) == hash_de(pdf)
    if igual:
        return "NÃO assinada (arquivo igual ao enviado)"
    if data or assinou:
        return f"APROVADA — data {data or '(sem data no campo)'}"
    return "mexida, mas sem data no campo — conferir olhando o PDF" + (" (tem marca/imagem)" if desenhos else "")


def main():
    pasta = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RAIZ, "dados", "fichas_assinadas")
    pdfs = sorted(glob.glob(os.path.join(pasta, "*.pdf")))
    if not pdfs:
        print("Nenhum PDF em", pasta)
    for f in pdfs:
        print(os.path.basename(f), "->", situacao(f))
    originais = {os.path.basename(f) for f in glob.glob(os.path.join(ORIGINAIS, "*.pdf"))}
    faltam = sorted(originais - {os.path.basename(f) for f in pdfs})
    if faltam:
        print("\nAinda não voltaram:", ", ".join(faltam))


if __name__ == "__main__":
    main()
