// Ant.api: a Ada viva, em camadas de areia (corpo com a folha e antenas em quatro poses) que o CSS anima:
// a Ada balança devagar sob o peso da folha e as antenas tateiam o ar.
// feliz: a cabeça sobe com a folha erguida, as antenas apontam para cima e ela dá um pulinho. pensa: as antenas se erguem, curiosas.
// murcha (erro): a cabeça baixa, as antenas caem e a folha pende. O corpo também tem uma imagem por pose (a cabeça gira no pescoço). Com "reduzir movimento" só troca a pose.
import { h } from './ui.js';

const POSES = ['normal', 'feliz', 'pensa', 'murcha'];
const ESTADOS = ['feliz', 'pensa', 'murcha'];

export function adaVivo({ classe = '' } = {}) {
  const img = (n, cls) => h('img', { class: cls, src: `img/ada-${n}.webp`, alt: '', width: 290, height: 260, decoding: 'async' });
  const el = h('div', { class: `ada-viva ${classe}`, 'aria-hidden': 'true' },
    h('div', { class: 'ada-balanca' }, POSES.map(p => img(p === 'normal' ? 'corpo' : `corpo-${p}`, `ada-corpo ada-corpo-${p}`)), POSES.map(p => img(`antenas-${p}`, `ada-antenas ada-ant-${p}`))));
  let tempo = null, vez = 0;
  // a Ada só aparece quando todas as camadas carregaram: nunca uma antena solta no ar
  el.classList.add('ada-esperando');
  const imgs = [...el.querySelectorAll('img')];
  Promise.all(imgs.map(i => (i.decode ? i.decode() : Promise.resolve()).catch(() => {}))).then(() => el.classList.remove('ada-esperando'));
  return {
    el,
    reagir(tipo) {
      const minha = ++vez;
      el.classList.remove(...ESTADOS);
      void el.offsetWidth;
      if (!tipo || minha !== vez) return;
      el.classList.add(tipo);
      clearTimeout(tempo);
      // a alegria e a tristeza ficam até a próxima resposta; o "pensando" passa sozinho
      if (tipo === 'pensa') tempo = setTimeout(() => el.classList.remove(tipo), 2200);
    },
  };
}
