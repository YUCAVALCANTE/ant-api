// Ant.api: peças de tela (HTML e SVG sem innerHTML; o texto do conteúdo nunca vira HTML).
import { t, tx, L } from './i18n.js';

export function h(tag, attrs = {}, ...filhos) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2), v);
    else if (k === 'class') el.className = v;
    else el.setAttribute(k, v === true ? '' : v);
  }
  const codigo = CODIGO.has(tag);
  for (const f of filhos.flat(Infinity)) if (f != null && f !== false) el.append(...(f instanceof Node ? [f] : codigo ? [String(f)] : semQuebraHifen(String(f))));
  if (codigo) for (const sq of el.querySelectorAll('span.sq')) sq.replaceWith(sq.textContent);
  return el;
}
// Termos com hífen ("trade-offs", "pré-condições") não quebram no hífen: cada palavra com hífen vai num span.sq
// (white-space: nowrap). O texto não muda; código (pre, code...) fica como está.
const CODIGO = new Set(['pre', 'code', 'kbd', 'samp', 'textarea', 'option', 'script', 'style', 'title']);
const HIFEN = /(?<![\p{L}\p{N}_-])[\p{L}\p{N}_]+(?:-[\p{L}\p{N}_]+)+(?![\p{L}\p{N}_-])/gu;
export function semQuebraHifen(txt) {
  if (!txt.includes('-')) return [txt];
  const out = []; let i = 0;
  for (const m of txt.matchAll(HIFEN)) {
    if (m.index > i) out.push(txt.slice(i, m.index));
    const sq = document.createElement('span'); sq.className = 'sq'; sq.textContent = m[0]; out.push(sq);
    i = m.index + m[0].length;
  }
  if (i < txt.length) out.push(txt.slice(i));
  return out;
}
const NS = 'http://www.w3.org/2000/svg';
export function s(tag, attrs = {}, ...filhos) {
  const el = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs || {})) if (v != null && v !== false) el.setAttribute(k, v === true ? '' : v);
  for (const f of filhos.flat(Infinity)) if (f != null && f !== false) el.append(f instanceof Node ? f : document.createTextNode(String(f)));
  return el;
}

let vivo;
export function anunciar(msg) {
  vivo = vivo || document.getElementById('anuncio');
  if (!vivo) return;
  vivo.textContent = '';
  setTimeout(() => { vivo.textContent = msg; }, 50);
}

// Ação sem volta: o primeiro clique só pergunta e quem confirma é outro clique, separado.
// Duplo clique, toque duplo e tecla segurada contam como um clique só.
export function cliqueSeparado() {
  let ultimo = -1e9;
  return e => { const colado = e.detail > 1 || e.timeStamp - ultimo < 600; ultimo = e.timeStamp; return !colado; };
}

export const limpar = el => {
  el.replaceChildren();
  return { append: (...k) => { el.append(...k.flat(Infinity).filter(x => x != null && x !== false)); return el; } };
};

// Texto do conteúdo com **destaque** e `código` (nada de HTML vindo do JSON)
export function rico(o, tag = 'p', attrs = {}) {
  const el = h(tag, attrs);
  String(tx(o)).split(/(\*\*[^*]+\*\*|`[^`]+`)/).forEach(p => {
    if (/^\*\*[^*]+\*\*$/.test(p)) el.append(h('strong', {}, ...pedacos(p.slice(2, -2))));
    else if (/^`[^`]+`$/.test(p)) el.append(h('code', {}, p.slice(1, -1)));
    else if (p) el.append(...semQuebraHifen(p));
  });
  return el;
}
const pedacos = s => s.split(/(`[^`]+`)/).filter(Boolean).map(p => (/^`[^`]+`$/.test(p) ? h('code', {}, p.slice(1, -1)) : p));

const QUEM = { ada: 'quemAda', tico: 'quemTico', ruth: 'quemRuth' };
export const nomeQuem = q => t(QUEM[q] || 'quemAda');
export const retrato = (quem, classe = '') => h('img', { class: `retrato ${classe}`, src: `img/retrato-${quem}.webp`, alt: '', width: 72, height: 72 });

// Fala de um personagem: o bicho de areia de corpo inteiro, no chão da câmara, e o balão ao lado
const CORPO = { ada: ['ada.webp', 290, 260], tico: ['tico.webp', 190, 110], ruth: ['ruth.webp', 205, 100] };
export function fala(quem, ...conteudo) {
  const [src, w, ht] = CORPO[quem] || CORPO.ada;
  return h('div', { class: `fala fala-${quem}` }, h('img', { class: 'fala-corpo', src: `img/${src}`, alt: '', width: w, height: ht }), h('div', { class: 'fala-lamina' }, h('p', { class: 'fala-quem' }, nomeQuem(quem)), ...conteudo));
}

export const numeroBR = n => String(n).replace('.', L(',', '.'));
