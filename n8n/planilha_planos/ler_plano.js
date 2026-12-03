// Lê o texto de UM plano de corte da Fornecedor (como o bloco "Extract from File" do n8n devolve)
// e monta a linha da planilha "Planos Fornecedor.xlsx".
// Este arquivo é colado dentro do bloco Code do n8n pelo montador (montar_fluxo_planilha.js)
// e também é usado pelos testes (testes/testar_ler_plano.js).
//
// larguraNaLista: { 'MOBL0044': 1040, ... } — largura de cada código na Lista de Numeração
// (usada quando o PDF não traz a largura do item).

const DATA = /\b(\d{2})\/(\d{2})\/(\d{4})\b/;

function paraISO(dd, mm, aaaa) {
  return `${aaaa}-${mm}-${dd}`;
}

// Regra do Tipo do Corte para UM item (regra passada pelo PCP em 2026-12-03):
//  - rolo (MORL...)                          -> CL1
//  - trapézio                                -> CL+CT1+GL2
//  - blank/chapa: largura até 550 mm -> CT3, acima -> CT1
//  - bobina JÁ na largura do item: não passa no CL, vai direto para o CT
function tipoDoItem(item, larguraBobina) {
  if (item.largura == null) {
    return { partes: [], duvida: `largura do ${item.codigo} não está no plano nem na Lista de Numeração` };
  }
  const direto = larguraBobina != null && item.largura === larguraBobina;
  if (/TRAP/i.test(item.descricao)) {
    return direto
      ? { partes: ['CT1', 'GL2'], duvida: `trapézio ${item.codigo} com a bobina já na largura (${item.largura} mm): conferir` }
      : { partes: ['CL', 'CT1', 'GL2'] };
  }
  if (item.codigo[2] === 'R') return { partes: ['CL'] };
  const ct = item.largura <= 550 ? 'CT3' : 'CT1';
  return { partes: direto ? [ct] : ['CL', ct] };
}

// Junta os itens do plano num Tipo do Corte só (ex.: rolo + blank -> CL+CT3)
function tipoDoPlano(itens, larguraBobina) {
  const partes = new Set();
  const duvidas = [];
  for (const item of itens) {
    const t = tipoDoItem(item, larguraBobina);
    t.partes.forEach(p => partes.add(p));
    if (t.duvida) duvidas.push(t.duvida);
  }
  const cts = ['CT1', 'CT3'].filter(c => partes.has(c));
  if (cts.length > 1) duvidas.push('itens vão para máquinas diferentes (CT1 e CT3): conferir');
  if (!partes.size) return { tipo: '', duvidas };
  if (partes.size === 1 && partes.has('CL')) return { tipo: 'CL1', duvidas };
  const tipo = [partes.has('CL') ? 'CL' : null, ...cts, partes.has('GL2') ? 'GL2' : null]
    .filter(Boolean).join('+');
  return { tipo, duvidas };
}

function lerPlano(texto, larguraNaLista = {}) {
  const linhas = String(texto).split('\n').map(l => l.trim());
  const problemas = [];

  // Cabeçalho: "BB-4642 533152/001 684036 1000 2500" = bobina, lote IEB, OV-Benef, largura, peso
  // (às vezes falta o lote IEB: "RL-9688 5330140301 240 1290")
  let bobina = '', lote = '', larguraBobina = null, peso = null;
  const cab = linhas.find(l => /^(BB|RL|BBA|BBP|[A-Z]{2,3})-\d+\s+\S+\s+.*\d+\s+\d+$/.test(l));
  if (cab) {
    const p = cab.split(/\s+/);
    bobina = p[0];
    peso = Number(p[p.length - 1]);
    larguraBobina = Number(p[p.length - 2]);
    lote = p[p.length - 3];
  } else {
    problemas.push('não achei a linha da bobina (BOBINA / LOTE / OV / Largura / Peso)');
  }

  // Data do plano: a única linha que tem só uma data (as datas de entrega ficam nas linhas dos itens).
  // A posição dela muda de um PDF para outro.
  let dataPlano = '';
  const linhaData = linhas.find(l => new RegExp('^' + DATA.source + '$').test(l));
  if (linhaData) {
    const m = linhaData.match(DATA);
    dataPlano = paraISO(m[1], m[2], m[3]);
  }
  if (!dataPlano) problemas.push('não achei a data do plano');

  // Itens: "MORL0790 532" (a largura pode vir na linha de baixo) e, depois, a descrição
  const itens = [];
  for (let i = 0; i < linhas.length; i++) {
    const m = linhas[i].match(/^(MO[A-Z]{1,3}P?\d{3,5})(?:\s+(\d+))?$/);
    if (!m) continue;
    let largura = m[2] ? Number(m[2]) : null;
    let j = i + 1;
    if (largura == null && /^\d+$/.test(linhas[j] ?? '')) largura = Number(linhas[j++]);
    const descricao = linhas[j] ?? '';
    const entrega = descricao.match(new RegExp(DATA.source + '(?!.*' + DATA.source + ')'));
    const codigo = m[1];
    if (largura == null && larguraNaLista[codigo] != null) largura = Number(larguraNaLista[codigo]);
    itens.push({
      codigo, largura, descricao,
      entrega: entrega ? paraISO(entrega[1], entrega[2], entrega[3]) : '',
    });
  }
  if (!itens.length) problemas.push('nenhum código MO... encontrado no plano');

  // Prazo de Entrega: a data de entrega mais cedo entre os itens
  const prazos = itens.map(i => i.entrega).filter(Boolean).sort();
  const prazo = prazos[0] ?? '';
  if (itens.length && !prazo) problemas.push('não achei a data de entrega');

  const { tipo, duvidas } = tipoDoPlano(itens, larguraBobina);
  return {
    data_plano: dataPlano,          // coluna A
    bobina,                         // coluna B
    lote,                           // coluna C
    prazo,                          // coluna D
    tipo_corte: tipo,               // coluna E
    tipo_corte_conferir: duvidas,   // se tiver algo: coluna E em amarelo, com comentário
    peso,                           // coluna G
    itens: [...new Set(itens.map(i => i.codigo))], // colunas J, K, L...
    largura_bobina: larguraBobina,
    problemas,
  };
}

if (typeof module !== 'undefined') module.exports = { lerPlano, tipoDoPlano };
