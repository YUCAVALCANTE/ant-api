// Ant.api: tela focada das missões, da revisão e do teste "Já sei um pouco" (o mesmo jeito do Coral.py e do Silk.web):
// topo com "‹ Code Fauna", a marca, a barra de progresso e o ✕; conteúdo no centro; botões fixos na base do aquário.
import { oiDaTela } from './espera.js';
import { L } from './i18n.js';
import { h, limpar } from './ui.js';

export function abrirFoco(raiz, { fechar = '#/', rotuloFechar } = {}) {
  document.body.classList.add('em-foco');
  const barra = h('i');
  const caixa = h('div', { class: 'foco-barra', role: 'progressbar', 'aria-label': L('Progresso da missão', 'Mission progress'), 'aria-valuemin': '0', 'aria-valuemax': '100', 'aria-valuenow': '0' }, barra);
  const corpo = h('div', { class: 'foco-corpo' });
  const lado = h('aside', { class: 'foco-lado', 'aria-label': L('Ada e as palavras do caso', 'Ada and the words of the case') });
  const botoes = h('div', { class: 'piso-botoes' });
  // quando a página continua abaixo do piso, uma setinha avisa (e leva até lá)
  const mais = h('div', { class: 'piso-mais', 'aria-hidden': 'true', hidden: true, onclick: () => scrollBy({ top: innerHeight * .6, behavior: 'smooth' }) }, L('continua', 'more below'), h('span', { 'aria-hidden': 'true' }, ' ↓'));
  const piso = h('div', { class: 'piso-dentro' }, mais, botoes);
  limpar(raiz).append(h('div', { class: 'foco' },
    h('header', { class: 'foco-topo' },
      h('a', { class: 'voltar-cf', href: '/code-fauna/', 'aria-label': L('Voltar para a Code Fauna', 'Back to Code Fauna') }, h('span', { 'aria-hidden': 'true' }, '‹'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
      h('span', { class: 'marca' }, 'Ant', h('b', {}, '.api')),
      caixa,
      h('a', { class: 'foco-fechar', href: fechar, 'aria-label': rotuloFechar || L('Fechar e voltar à rede', 'Close and go back to the network') }, h('span', { 'aria-hidden': 'true' }, '✕'))),
    // embaixo das perguntas curtas, o túnel continua com formigas carregando folhas (só aparece quando sobra espaço)
    h('div', { class: 'palco' }, h('div', { class: 'palco-trilha', 'aria-hidden': 'true' }), corpo, lado),
    h('div', { class: 'piso' }, piso)));
  const foco = raiz.querySelector('.foco');
  // o conteúdo reserva embaixo a altura real do piso (que cresce quando a Ada fala no celular)
  const medir = () => {
    if (!piso.isConnected) return;
    foco.style.setProperty('--piso-alto', `${Math.ceil(piso.getBoundingClientRect().height)}px`);
    const resta = document.documentElement.scrollHeight - scrollY - innerHeight;
    // o túnel de baixo só aparece inteiro: se a câmara do lado desce até ele, ele some
    const trilha = foco.querySelector('.palco-trilha');
    if (trilha) { const tt = trilha.getBoundingClientRect(), lb = lado.getBoundingClientRect(); trilha.classList.toggle('sem-trilha', lb.height > 0 && lb.bottom > tt.top + tt.height * 0.6); }
    mais.hidden = resta < 40;
  };
  if ('ResizeObserver' in window) { const ro = new ResizeObserver(medir); ro.observe(piso); ro.observe(corpo); ro.observe(lado); }
  const aoRolar = () => { if (!piso.isConnected) { removeEventListener('scroll', aoRolar); removeEventListener('resize', aoRolar); return; } medir(); };
  addEventListener('scroll', aoRolar, { passive: true });
  addEventListener('resize', aoRolar, { passive: true });
  requestAnimationFrame(medir);
  // com a pessoa parada, o bicho à vista dá um oi (o gesto é a classe `acena`, que não mexe na expressão dele)
  const tela = raiz.querySelector('.foco');
  oiDaTela(tela, () => [...tela.querySelectorAll('.no-palco'), ...tela.querySelectorAll('.fala img, .fala-rosto, .retrato')], () => {});
  return {
    corpo, lado, botoes, piso,
    // a Ada e o balão: no computador ficam na câmara ao lado; no celular, no piso. No celular o balão fica recolhido num
    // botãozinho de fala junto da Ada (o piso ocupa só uma linha); abre sozinho quando a fala é uma dica pedida
    // (balao.dataset.abrir = '1') e recolhe de novo depois do tempo de ler. Tocar no botão (ou na Ada) mostra a fala.
    ada(vivo, balao, rotuloAbre) {
      const base = h('div', { class: 'lado-base' });
      lado.append(base);
      const cel = matchMedia('(max-width: 760px)');
      let recolher = null;
      const abre = h('button', { type: 'button', class: 'balao-abre', 'aria-expanded': 'false', 'aria-label': rotuloAbre || L('Mostrar o que a Ada disse', 'Show what Ada said'),
        onclick: () => (balao.classList.contains('recolhido') ? mostrar() : fechar()) }, h('span', { 'aria-hidden': 'true' }, '…'));
      const fechar = () => { clearTimeout(recolher); balao.classList.add('recolhido'); abre.setAttribute('aria-expanded', 'false'); requestAnimationFrame(medir); };
      const mostrar = () => {
        balao.classList.remove('recolhido');
        abre.classList.remove('nova');
        abre.setAttribute('aria-expanded', 'true');
        clearTimeout(recolher);
        if (!cel.matches) return;
        const letras = balao.textContent.length;
        recolher = setTimeout(fechar, Math.min(16000, Math.max(6000, 2000 + letras * 60)));
        requestAnimationFrame(medir);
      };
      const novaFala = () => {
        if (!cel.matches) { mostrar(); return; }
        const abrir = balao.dataset.abrir === '1';
        delete balao.dataset.abrir;
        if (abrir) mostrar();
        else { fechar(); if (balao.textContent.trim()) abre.classList.add('nova'); }
      };
      const colocar = () => {
        if (cel.matches) { piso.insertBefore(vivo.el, mais); piso.insertBefore(abre, mais); piso.insertBefore(balao, botoes); fechar(); }
        else { abre.remove(); base.append(balao, vivo.el); mostrar(); }
      };
      colocar();
      cel.addEventListener('change', colocar);
      new MutationObserver(novaFala).observe(balao, { childList: true });
      balao.addEventListener('pointerdown', () => clearTimeout(recolher));
      vivo.el.addEventListener('click', mostrar);
      return { base, mostrar };
    },
    progresso(frac) {
      const p = Math.max(0.03, Math.min(1, frac)); // um fio de luz já no começo: a barra nunca parece um campo vazio
      barra.style.width = `${(p * 100).toFixed(1)}%`;
      caixa.setAttribute('aria-valuenow', String(Math.round(p * 100)));
      caixa.classList.remove('andando'); void caixa.offsetWidth; caixa.classList.add('andando'); // a formiga dá uns passinhos
    },
  };
}
export function fecharFoco() { document.body.classList.remove('em-foco'); }
