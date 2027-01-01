// Ant.api: os sons do jogo, calculados na hora com Web Audio, sem nenhum arquivo. Potes de barro, sementes e terra.
// Dois controles nos ajustes: os sons do jogo e a voz do bicho. Nada toca antes do primeiro toque da pessoa.
let ligado = true, voz = true, a = null, ultimo = 0;
export const somLigado = () => ligado;
export const vozLigada = () => voz;
export function ligarSons(sons, bicho) { ligado = !!sons; voz = !!bicho; }

const vezes = (n, f) => { for (let i = 0; i < n; i++) f(i); };
const BARRO = [[1, 1, 1], [1.52, .35, .5], [2.6, .15, .25]];
const mesa = (a, saida) => {
  const tom = (f, t, d, v, tipo = 'sine', { ate = f, ataque = 0.006, meio = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t);
    if (meio) o.frequency.exponentialRampToValueAtTime(meio, t + d * 0.4);
    o.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    o.connect(g).connect(saida); o.start(t); o.stop(t + d + 0.03);
  };
  const sopro = (t, d, v, f, { ate = f, q = 1, ataque = 0.01, tipo = 'bandpass' } = {}) => {
    const n = Math.ceil(a.sampleRate * d), b = a.createBuffer(1, n, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1;
    const s = a.createBufferSource(), k = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; k.type = tipo; k.Q.value = q; k.frequency.setValueAtTime(f, t); k.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    s.connect(k).connect(g).connect(saida); s.start(t);
  };
  const sino = (f, t, d, v, p = [[1, 1, 1], [2, .4, .7], [3.01, .22, .45]], tipo = 'sine') => p.forEach(([m, w, e]) => tom(f * m, t, d * e, v * w, tipo));
  const batida = (f, t, d, v, tipo = 'triangle', cai = 0.55) => tom(f, t, d, v, tipo, { ate: f * cai, ataque: 0.003 });
  const voz = (t, d, v, alt, formas, { tremor = 0, q = 5, ataque = 0.04, solta = 0.35, tipo = 'sawtooth', ar = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(), linha = (p, L) => L.forEach((x, i) => i ? p.linearRampToValueAtTime(x, t + d * i / (L.length - 1)) : p.setValueAtTime(x, t));
    o.type = tipo; linha(o.frequency, alt.length > 1 ? alt : [alt[0], alt[0]]);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.setValueAtTime(v, t + Math.max(ataque, d * (1 - solta))); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    let fim = g; if (tremor) { const m = a.createGain(), l = a.createOscillator(), p = a.createGain(); m.gain.value = 0.55; p.gain.value = 0.45; l.frequency.value = tremor; l.connect(p).connect(m.gain); g.connect(m); fim = m; l.start(t); l.stop(t + d); }
    formas.forEach(([L, w]) => { const k = a.createBiquadFilter(), z = a.createGain(); k.type = 'bandpass'; k.Q.value = q; linha(k.frequency, L.length > 1 ? L : [L[0], L[0]]); z.gain.value = w; o.connect(k).connect(z).connect(g); if (ar) sopro(t, d, v * w * ar, L[0], { ate: L.at(-1), q, ataque }); });
    fim.connect(saida); o.start(t); o.stop(t + d + 0.05);
  };
  return { tom, sopro, sino, batida, voz, a, saida };
};
const VOLUME = {certo: 0.24, erro: 0.4, pagina: 1.26, fim: 0.18, bicho: 0.68};
const SONS = {
  pagina: ({ sopro }, t) => { vezes(6, i => sopro(t + i * .035, .02, .4 + (i % 2) * .2, 2600 + (i % 3) * 700, { q: 3, ataque: .002 })); return .25; },
  certo: ({ sino, sopro }, t) => { sino(330, t, .28, .6, BARRO); sino(494, t + .12, .5, .6, BARRO); vezes(3, i => sopro(t + .12 + i * .05, .04, .35, 5500, { q: 1.5 })); return .7; },
  erro: ({ batida, sopro }, t) => { batida(180, t, .2, .7); sopro(t + .02, .3, .5, 1100, { ate: 350, q: .8 }); vezes(4, i => sopro(t + .2 + i * .06, .03, .35, 1800 - i * 250, { q: 3 })); return .55; },
  fim: ({ sino, sopro }, t) => { [[330, 0], [330, .15], [494, .3], [440, .45], [587, .6], [660, .75], [988, .95]].forEach(([f, d], i) => { sino(f, t + d, i > 5 ? 1 : .35, .5, BARRO); sopro(t + d + .075, .04, .3, 5500); }); return 1.9; },
  bicho: ({ voz, batida }, t) => { voz(t, .11, .6, [620, 760], [[[500, 620], .8], [[2500, 2800], .7], [[3400], .3]], { q: 6, ataque: .015, solta: .5 }); voz(t + .17, .26, .7, [700, 1080, 980], [[[520, 700, 620], .8], [[2600, 3000, 2800], .7], [[3600], .3]], { q: 6, ataque: .02, solta: .5 }); [.52, .59, .66, .73].forEach((d, i) => batida(i % 2 ? 1500 : 1200, t + d, .035, .3, 'triangle', .8)); return .85; },
};
function tocar(nome) {
  if (document.hidden || (navigator.userActivation && !navigator.userActivation.hasBeenActive)) return;
  try {
    a ||= new (window.AudioContext || window.webkitAudioContext)();
    if (a.state === 'suspended') a.resume();
    const g = a.createGain(); g.gain.value = VOLUME[nome]; g.connect(a.destination);
    SONS[nome](mesa(a, g), a.currentTime + 0.02);
  } catch { /* sem áudio, sem problema */ }
}
// dois sons no mesmo instante viram um só
function efeito(nome) {
  if (!ligado || performance.now() - ultimo < 250) return;
  ultimo = performance.now(); tocar(nome);
}
export const som = { certo: () => efeito('certo'), erro: () => efeito('erro'), pagina: () => efeito('pagina'), fim: () => efeito('fim') };
let falou = 0;
export function vozDoBicho() {
  if (!voz || performance.now() - falou < 900) return;
  falou = performance.now(); tocar('bicho');
}
