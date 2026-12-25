// Ant.api: a bancada. Um servidor simulado por tabela de decisão (conteudo.py confere a solução no build).
// modo "cliente": a pessoa monta o pedido (método, rota, cabeçalhos) e vê o que o servidor responde.
// modo "servidor": a pessoa escolhe como o servidor responde a cada situação e vê o que o cliente recebe.
// Cada teste tem uma lista de casos; vale o primeiro cujo "se" combina com a escolha (valor ou lista de valores).
import { t, tx, L } from './i18n.js';
import { h } from './ui.js';

let serie = 0;

export function casa(se, cfg) {
  return Object.entries(se || {}).every(([k, v]) => (Array.isArray(v) ? v.includes(cfg[k]) : cfg[k] === v));
}
export function resultado(testes, cfg) {
  return testes.map(te => {
    const c = te.casos.find(x => casa(x.se, cfg)) || te.casos[te.casos.length - 1];
    return { nome: te.nome, pedido: te.pedido, resposta: c.resposta, ok: !!c.ok };
  });
}

// no modo cliente o pedido traz as escolhas no lugar das palavras em maiúsculas (METODO, ROTA, TIPO...)
function montarPedido(pedido, campos, cfg) {
  let txt = tx(pedido);
  for (const c of campos) {
    const v = c.valores.find(x => x.v === cfg[c.id]);
    if (v) txt = txt.replace(new RegExp(`\\b${c.id.toUpperCase()}\\b`, 'g'), tx(v.rotulo));
  }
  return txt;
}

export function bancada(ex) {
  const cfg = { ...ex.inicial };
  let rodada = null, cfgRodada = null, travado = false;
  const prefixo = `bc${++serie}`;
  // cada campo é um grupo de rádios (fieldset + legend): as escolhas são fichas de areia numa câmara, todas à vista
  const campos = ex.campos.map((c, i) => {
    const nome = `${prefixo}-${i}`;
    const radios = c.valores.map((v, j) => h('input', { type: 'radio', class: 'visualmente-oculto', name: nome, id: `${nome}-${j}`, value: String(j), checked: v.v === cfg[c.id],
      onchange: () => { cfg[c.id] = v.v; desatualizar(); } }));
    const fichas = c.valores.map((v, j) => h('label', { class: 'bc-op', for: `${nome}-${j}` }, radios[j], h('span', {}, tx(v.rotulo))));
    return { c, radios, el: h('fieldset', { class: 'bc-campo' }, h('legend', {}, tx(c.rotulo)), h('div', { class: 'bc-ops' }, fichas)) };
  });
  const lista = h('ol', { class: 'bc-testes', 'aria-label': L('Resultado dos testes', 'Test results') });
  const status = h('p', { class: 'bc-status', 'aria-live': 'polite' }, L('Escolha e aperte Rodar os testes.', 'Choose and press Run the tests.'));
  const botao = h('button', { type: 'button', class: 'btn couro bc-rodar', onclick: rodar }, L('Rodar os testes', 'Run the tests'));
  const cliente = ex.modo === 'cliente';

  function desatualizar() {
    if (!rodada) return;
    lista.classList.add('velho');
    status.textContent = L('Você mudou uma escolha: rode os testes de novo.', 'You changed a choice: run the tests again.');
  }

  function rodar() {
    if (travado) return;
    rodada = resultado(ex.testes, cfg); cfgRodada = JSON.stringify(cfg);
    lista.classList.remove('velho');
    lista.replaceChildren(...rodada.map(r => h('li', { class: `bc-teste ${r.ok ? 'passou' : 'falhou'}` },
      h('p', { class: 'bc-nome' }, h('span', { class: 'bc-marca', 'aria-hidden': 'true' }, r.ok ? '✓' : '✗'), h('b', {}, tx(r.nome)),
        h('span', { class: 'visualmente-oculto' }, r.ok ? L(': passou.', ': passed.') : L(': falhou.', ': failed.'))),
      h('div', { class: 'bc-troca' },
        h('div', { class: 'bc-lado' }, h('p', { class: 'bc-rot' }, cliente ? L('Seu pedido', 'Your request') : L('Pedido que chega', 'Incoming request')), h('pre', {}, montarPedido(r.pedido, ex.campos, cfg))),
        h('div', { class: 'bc-lado' }, h('p', { class: 'bc-rot' }, cliente ? L('O servidor responde', 'The server replies') : L('O que o cliente recebe', 'What the client gets')), h('pre', {}, tx(r.resposta)))))));
    const ok = rodada.every(r => r.ok), n = rodada.filter(r => r.ok).length;
    status.textContent = ok ? L(`Os ${n} testes passaram. Aperte Verificar.`, `All ${n} tests passed. Press Check.`)
      : L(`${n} de ${rodada.length} testes passaram. Leia a resposta dos que falharam.`, `${n} of ${rodada.length} tests passed. Read the replies of the ones that failed.`);
    lista.dispatchEvent(new CustomEvent('testes-rodaram', { bubbles: true, detail: { ok } }));
  }

  const el = h('div', { class: `bancada-ex modo-${ex.modo}` },
    h('p', { class: 'bc-modo' }, cliente ? L('Você é o cliente: monte o pedido.', 'You are the client: build the request.') : L('Você é o servidor: escolha como responder.', 'You are the server: choose how to reply.')),
    h('div', { class: 'bc-campos', role: 'group', 'aria-labelledby': `${prefixo}-tit` }, h('p', { class: 'bc-campos-tit', id: `${prefixo}-tit` }, cliente ? L('O pedido', 'The request') : L('Como o servidor responde', 'How the server replies')), campos.map(c => c.el)),
    h('div', { class: 'bc-acoes' }, botao, status), lista);
  return {
    el, focar: () => campos[0]?.radios.find(r => r.checked) || campos[0]?.radios[0],
    conferir() {
      if (!rodada) return { vazio: t('treineAntes') };
      if (cfgRodada !== JSON.stringify(cfg)) return { vazio: t('treineDeNovo') };
      const falhas = rodada.filter(r => !r.ok).length;
      if (!falhas) return { ok: true, detalhe: `bancada ${cfgRodada}` };
      return { ok: false, quase: falhas === 1, msg: L(`${falhas} ${falhas > 1 ? 'testes ainda falham' : 'teste ainda falha'}. Leia o que o outro lado recebeu.`, `${falhas} test${falhas > 1 ? 's still fail' : ' still fails'}. Read what the other side got.`), detalhe: `bancada ${cfgRodada}` };
    },
    travar() { travado = true; botao.disabled = true; campos.forEach(c => c.radios.forEach(r => { r.disabled = true; })); },
  };
}

