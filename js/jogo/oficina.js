// Ant.api: a oficina. A pessoa escreve a função tratar(pedido, ctx) e roda a bateria de pedidos num Worker
// (js/jogo/oficina-worker.js), com prazo: um laço infinito não trava a página. O código fica guardado neste aparelho.
import { t, tx, L } from './i18n.js';
import { trabalhando } from './espera.js';
import { h, cliqueSeparado } from './ui.js';

let serie = 0;
const PRAZO = 2500;

function chaveDe(ex) {
  let x = 0; const s = JSON.stringify(ex.enunciado) + ex.inicial;
  for (let i = 0; i < s.length; i++) x = (x * 31 + s.charCodeAt(i)) | 0;
  return `ant-api:codigo:${(x >>> 0).toString(36)}`;
}
const ler = k => { try { return localStorage.getItem(k); } catch { return null; } };
const gravar = (k, v) => { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch { /* sem armazenamento */ } };

export function rodarNoWorker(codigo, testes) {
  return new Promise(resolve => {
    let w;
    try { w = new Worker(new URL('./oficina-worker.js', import.meta.url), { type: 'module' }); }
    catch { resolve({ erro: L('Este navegador não deixou rodar o código.', 'This browser would not run the code.') }); return; }
    const fim = setTimeout(() => { w.terminate(); resolve({ erro: L(`O código passou de ${PRAZO / 1000} segundos e foi parado. Tem algum laço que nunca termina?`, `The code ran over ${PRAZO / 1000} seconds and was stopped. Is there a loop that never ends?`) }); }, PRAZO);
    w.onmessage = e => { clearTimeout(fim); w.terminate(); resolve(e.data); };
    w.onerror = e => { clearTimeout(fim); w.terminate(); resolve({ erro: e.message || L('Erro ao rodar o código.', 'Error running the code.') }); };
    w.postMessage({ codigo, testes });
  });
}

const linhaPedido = p => `${p.metodo || 'GET'} ${p.rota || '/'}`;
function resumoResposta(r) {
  const cab = Object.entries(r.cabecalhos || {}).map(([k, v]) => `${k}: ${v}`).join('\n');
  const corpo = r.corpo === undefined ? '' : JSON.stringify(r.corpo, null, 1);
  return [`${r.status ?? L('(sem status)', '(no status)')}`, cab, corpo && `\n${corpo.length > 600 ? `${corpo.slice(0, 600)}…` : corpo}`].filter(Boolean).join('\n');
}
function detalhePedido(p) {
  const cab = Object.entries(p.cabecalhos || {}).map(([k, v]) => `${k}: ${v}`).join('\n');
  const corpo = p.corpo == null ? '' : typeof p.corpo === 'string' ? p.corpo : JSON.stringify(p.corpo);
  return [linhaPedido(p), cab, corpo && `\n${corpo}`].filter(Boolean).join('\n');
}

export function oficina(ex) {
  const chave = chaveDe(ex);
  const id = `of${++serie}`;
  let rodada = null, codigoRodado = null, travado = false, ocupado = false;
  const editor = h('textarea', { id, class: 'of-editor', spellcheck: 'false', autocapitalize: 'off', autocomplete: 'off', autocorrect: 'off', wrap: 'off', rows: String(Math.min(26, Math.max(12, ex.inicial.split('\n').length + 4))), 'aria-describedby': `${id}-dica` });
  editor.value = ler(chave) ?? ex.inicial;
  // Tab escreve dois espaços (como num editor de código); Esc solta o editor, e o próximo Tab sai dele
  let soltar = false;
  editor.addEventListener('keydown', e => {
    if (e.key === 'Escape') { soltar = true; return; }
    if (e.key === 'Tab' && !e.shiftKey && !soltar && !e.ctrlKey && !e.metaKey && !e.altKey) {
      e.preventDefault();
      const a = editor.selectionStart, b = editor.selectionEnd;
      editor.setRangeText('  ', a, b, 'end');
      editor.dispatchEvent(new Event('input'));
    } else if (e.key !== 'Shift') soltar = false;
  });
  editor.addEventListener('input', () => { gravar(chave, editor.value === ex.inicial ? null : editor.value); if (rodada) { lista.classList.add('velho'); status.textContent = L('Você mudou o código: rode os testes de novo.', 'You changed the code: run the tests again.'); } });
  // quando alguma linha passa da largura, uma setinha na borda direita avisa que dá para rolar (some ao chegar no fim)
  const rola = h('span', { class: 'of-rola', 'aria-hidden': 'true' }, '→');
  const vidro = h('div', { class: 'of-vidro' }, editor, rola);
  const medirLargura = () => { vidro.classList.toggle('transborda', editor.scrollWidth - editor.clientWidth - editor.scrollLeft > 4); };
  editor.addEventListener('scroll', medirLargura, { passive: true });
  editor.addEventListener('input', medirLargura);
  if ('ResizeObserver' in window) new ResizeObserver(medirLargura).observe(editor);
  const lista = h('ol', { class: 'of-testes', 'aria-label': L('Resultado dos testes', 'Test results') });
  const status = h('p', { class: 'of-status', 'aria-live': 'polite' }, L('Escreva a função e aperte Rodar os testes.', 'Write the function and press Run the tests.'));
  const botao = h('button', { type: 'button', class: 'btn couro of-rodar', onclick: rodar }, L('Rodar os testes', 'Run the tests'));
  const separado = cliqueSeparado();
  const recomecar = h('button', { type: 'button', class: 'btn fino of-recomecar', onclick: e => {
    if (travado || !separado(e)) return;
    if (!recomecar.dataset.confirma) { recomecar.dataset.confirma = '1'; recomecar.textContent = L('Apagar meu código? Clique de novo', 'Erase my code? Click again'); return; }
    delete recomecar.dataset.confirma; recomecar.textContent = L('Voltar ao código inicial', 'Back to the starting code');
    editor.value = ex.inicial; gravar(chave, null); editor.dispatchEvent(new Event('input')); editor.focus();
  } }, L('Voltar ao código inicial', 'Back to the starting code'));

  async function rodar() {
    if (travado || ocupado) return;
    ocupado = true; botao.disabled = true; status.textContent = L('Rodando os testes…', 'Running the tests…');
    const codigo = editor.value;
    const r = await trabalhando(rodarNoWorker(codigo, ex.testes));
    ocupado = false; botao.disabled = travado;
    rodada = r; codigoRodado = codigo; lista.classList.remove('velho');
    if (r.erro) {
      lista.replaceChildren(h('li', { class: 'of-teste falhou of-erro' }, h('p', { class: 'of-nome' }, h('span', { class: 'of-marca', 'aria-hidden': 'true' }, '✗'), h('b', {}, L('O código não rodou', 'The code did not run'))), h('pre', {}, r.erro)));
      status.textContent = r.erro;
      lista.dispatchEvent(new CustomEvent('testes-rodaram', { bubbles: true, detail: { ok: false } }));
      return;
    }
    lista.replaceChildren(...r.map((te, i) => {
      const ult = te.passos[te.passos.length - 1];
      const li = h('li', { class: `of-teste ${te.ok ? 'passou' : 'falhou'}` },
        h('p', { class: 'of-nome' }, h('span', { class: 'of-marca', 'aria-hidden': 'true' }, te.ok ? '✓' : '✗'), h('b', {}, tx(ex.testes[i].nome)),
          h('span', { class: 'visualmente-oculto' }, te.ok ? L(': passou.', ': passed.') : L(': falhou.', ': failed.'))));
      if (!te.ok && ult) {
        const k = te.passos.length;
        li.append(h('div', { class: 'of-falha' },
          te.passos.length > 1 ? h('p', { class: 'small' }, L(`Falhou no pedido ${k} de ${ex.testes[i].passos.length}.`, `Failed on request ${k} of ${ex.testes[i].passos.length}.`)) : null,
          h('ul', { class: 'of-motivos' }, ult.falhas.map(f => h('li', {}, f))),
          h('div', { class: 'bc-troca' },
            h('div', { class: 'bc-lado' }, h('p', { class: 'bc-rot' }, L('Pedido', 'Request')), h('pre', {}, detalhePedido(ult.pedido))),
            h('div', { class: 'bc-lado' }, h('p', { class: 'bc-rot' }, L('Sua resposta', 'Your response')), h('pre', {}, resumoResposta(ult.resposta))))));
      }
      return li;
    }));
    const ok = r.every(x => x.ok), n = r.filter(x => x.ok).length;
    status.textContent = ok ? L(`Os ${n} testes passaram. Aperte Verificar.`, `All ${n} tests passed. Press Check.`)
      : L(`${n} de ${r.length} testes passaram.`, `${n} of ${r.length} tests passed.`);
    lista.dispatchEvent(new CustomEvent('testes-rodaram', { bubbles: true, detail: { ok } }));
  }

  const solucao = h('div', { class: 'of-solucao', hidden: true },
    h('p', { class: 'bc-rot' }, L('Uma solução possível', 'One possible solution')), h('pre', { class: 'of-codigo' }, ex.solucao),
    h('button', { type: 'button', class: 'btn fino', onclick: () => { if (travado) return; editor.value = ex.solucao; editor.dispatchEvent(new Event('input')); editor.focus(); } }, L('Copiar para o editor', 'Copy into the editor')));

  const el = h('div', { class: 'oficina-ex' },
    h('details', { class: 'of-ajuda' }, h('summary', {}, h('span', { class: 'of-ajuda-ico', 'aria-hidden': 'true' }, '?'), h('span', { class: 'of-aj-longo' }, L('O que chega em pedido e ctx', 'What comes in pedido and ctx')), h('span', { class: 'of-aj-curto' }, L('Pedido e ctx', 'pedido and ctx')), h('span', { class: 'of-ajuda-abre', 'aria-hidden': 'true' })),
      h('ul', {},
        h('li', {}, h('code', {}, 'pedido.metodo'), ', ', h('code', {}, 'pedido.caminho'), ', ', h('code', {}, 'pedido.consulta'), L(' (a query já lida)', ' (the query, already parsed)')),
        h('li', {}, h('code', {}, 'pedido.cabecalhos'), L(' com os nomes em minúsculas', ' with lowercase names')),
        h('li', {}, h('code', {}, 'pedido.corpo'), L(' (JSON já lido; null se vazio; undefined se inválido) e ', ' (JSON already parsed; null if empty; undefined if invalid) and '), h('code', {}, 'pedido.corpoCru'), L(' (o texto exato)', ' (the exact text)')),
        h('li', {}, h('code', {}, 'ctx.dados'), L(' guarda o estado entre os pedidos do mesmo teste', ' keeps state between requests in the same test')),
        h('li', {}, h('code', {}, 'ctx.agora()'), L(' em milissegundos, ', ' in milliseconds, '), h('code', {}, 'ctx.novoId("ped")'), ', ', h('code', {}, 'ctx.hmacSha256Hex(segredo, texto)'), ', ', h('code', {}, 'ctx.iguaisTempoConstante(a, b)'), ', ', h('code', {}, 'ctx.log(...)')),
        h('li', {}, L('Devolva ', 'Return '), h('code', {}, '{ status, cabecalhos, corpo }'), L(' direto (sem async).', ' directly (no async).')))),
    h('label', { class: 'of-rot', for: id }, L('Seu código', 'Your code')),
    // a dica do teclado fica ao lado do rótulo no computador (não empurra os botões para baixo do piso); no celular, depois deles
    h('p', { class: 'small of-dica', id: `${id}-dica` }, L('Tab escreve dois espaços · Esc e depois Tab sai do editor · linha comprida: role para o lado.', 'Tab types two spaces · Esc then Tab leaves the editor · long line: scroll sideways.')),
    // linhas longas não quebram (uma instrução não se parte no meio): o editor rola na horizontal, com a barra à vista
    vidro,
    h('div', { class: 'bc-acoes' }, botao, recomecar, status),
    lista, solucao);
  return {
    el, focar: () => editor,
    conferir() {
      if (!rodada) return { vazio: t('treineAntes') };
      if (codigoRodado !== editor.value) return { vazio: t('treineDeNovo') };
      if (rodada.erro) return { ok: false, msg: rodada.erro, detalhe: 'oficina erro' };
      const falhas = rodada.filter(r => !r.ok).length;
      if (!falhas) return { ok: true, detalhe: 'oficina ok' };
      return { ok: false, quase: falhas === 1, msg: L(`${falhas} ${falhas > 1 ? 'testes ainda falham' : 'teste ainda falha'}. Abra o que falhou: ele mostra o pedido, a sua resposta e o que faltou.`, `${falhas} test${falhas > 1 ? 's still fail' : ' still fails'}. Open the failing one: it shows the request, your response and what was missing.`), detalhe: `oficina ${falhas}` };
    },
    exemplo() { solucao.hidden = false; },
    travar() { travado = true; botao.disabled = true; recomecar.disabled = true; editor.readOnly = true; },
  };
}
