/**
 * Boletim Infecto — backend na planilha Google (Apps Script).
 *
 * Como instalar (uma vez):
 * 1. Crie uma planilha Google chamada "Boletim Infecto - dados".
 * 2. Menu Extensões > Apps Script. Apague o conteúdo e cole este arquivo.
 * 3. Troque o valor de TOKEN abaixo por um código longo qualquer (ex.: 24 letras e números).
 * 4. Rode a função "configurar" uma vez (botão Executar) e autorize.
 * 5. Implantar > Nova implantação > Tipo "App da Web".
 *    Executar como: Eu.  Quem pode acessar: Qualquer pessoa.
 * 6. Copie a URL que termina em /exec e mande para o Claude.
 *
 * Nenhum dado de paciente deve ser gravado aqui.
 */
const TOKEN = 'TROQUE-ESTE-CODIGO';

const ABAS = {
  Feedback: ['quando', 'item_id', 'secao', 'tema', 'fonte', 'tipo_estudo', 'valor', 'origem'],
  Pulso: ['quando', 'nota', 'comentario'],
  Sugestoes: ['quando', 'texto'],
  Preferencias: ['tema', 'ajuste_manual']
};

function configurar() {
  const ss = SpreadsheetApp.getActive();
  Object.keys(ABAS).forEach(nome => {
    const sh = ss.getSheetByName(nome) || ss.insertSheet(nome);
    if (sh.getLastRow() === 0) sh.appendRow(ABAS[nome]);
    sh.setFrozenRows(1);
  });
}

function aba(nome) { return SpreadsheetApp.getActive().getSheetByName(nome); }
function json(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function limpa(s, n) { return String(s == null ? '' : s).slice(0, n || 300); }

/** Voto por item: o último vale. Evita contagem dupla quando um antivírus de e-mail abre os links. */
function registrarFeedback(p, origem) {
  const v = Number(p.v);
  if (!p.id || [1, -1, 0, 2].indexOf(v) < 0) return false;
  const sh = aba('Feedback');
  const dados = sh.getDataRange().getValues();
  for (let i = dados.length - 1; i >= 1; i--) {
    if (dados[i][1] === p.id && dados[i][6] !== 2 && v !== 2) { sh.deleteRow(i + 1); break; }
  }
  sh.appendRow([new Date(), limpa(p.id, 40), limpa(p.secao, 20), limpa(p.tema, 60), limpa(p.fonte, 60), limpa(p.tipo, 40), v, origem]);
  return true;
}

function doGet(e) {
  const p = e.parameter || {};
  if (p.k !== TOKEN) return json({ ok: false, erro: 'token' });
  if (p.acao === 'fb') {
    registrarFeedback(p, 'email');
    const msg = Number(p.v) === 1 ? 'Anotado: mais conteúdo assim.' : Number(p.v) === -1 ? 'Anotado: menos conteúdo assim.' : 'Anotado.';
    return HtmlService.createHtmlOutput('<meta name="viewport" content="width=device-width"><div style="font:18px system-ui;padding:40px 20px;text-align:center">' + msg + '<br><br><small>Pode fechar esta aba.</small></div>');
  }
  if (p.acao === 'prefs') return json({ ok: true, pesos: pesosPorTema() });
  return json({ ok: false, erro: 'acao' });
}

/** A página envia POST com Content-Type text/plain (sem preflight de CORS). */
function doPost(e) {
  let d = {};
  try { d = JSON.parse(e.postData.contents); } catch (err) { return json({ ok: false, erro: 'json' }); }
  if (d.k !== TOKEN) return json({ ok: false, erro: 'token' });
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    if (d.acao === 'fb') return json({ ok: registrarFeedback(d, 'pagina') });
    if (d.acao === 'pulso') { aba('Pulso').appendRow([new Date(), Number(d.nota) || 0, limpa(d.comentario, 1000)]); return json({ ok: true }); }
    if (d.acao === 'sugestao') { aba('Sugestoes').appendRow([new Date(), limpa(d.texto, 1000)]); return json({ ok: true }); }
    if (d.acao === 'pref') {
      const sh = aba('Preferencias'); const v = sh.getDataRange().getValues();
      let feito = false;
      for (let i = 1; i < v.length; i++) if (v[i][0] === d.tema) { sh.getRange(i + 1, 2).setValue(Number(d.ajuste) || 0); feito = true; }
      if (!feito) sh.appendRow([limpa(d.tema, 60), Number(d.ajuste) || 0]);
      return json({ ok: true, pesos: pesosPorTema() });
    }
    return json({ ok: false, erro: 'acao' });
  } finally { lock.releaseLock(); }
}

/** Peso por tema: soma dos votos dos últimos 60 dias (mais recentes valem mais) + ajuste manual. */
function pesosPorTema() {
  const agora = Date.now(); const pesos = {};
  aba('Feedback').getDataRange().getValues().slice(1).forEach(r => {
    const dias = (agora - new Date(r[0]).getTime()) / 864e5;
    if (dias > 60 || !r[3] || r[6] === 2) return;
    pesos[r[3]] = (pesos[r[3]] || 0) + Number(r[6]) * (dias < 14 ? 1 : 0.5);
  });
  aba('Preferencias').getDataRange().getValues().slice(1).forEach(r => {
    if (r[0]) pesos[r[0]] = (pesos[r[0]] || 0) + Number(r[1]) * 2;
  });
  return pesos;
}
