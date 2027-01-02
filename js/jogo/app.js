// Ant.api: abertura do jogo, rotas e telas do formigueiro (início, mapa das câmaras, mundo, diário, selos).
// Rotas: #/  #/mundo/N  #/missao/ID  #/revisao  #/diagnostico[/N]  #/projeto  #/diario  #/conquistas  #/certificado
import { aindaFechada } from './cuidados.js';
import { t, tx, L, getLang, setLang, idiomaInicial, nomeMundo, attrNome } from './i18n.js';
import { h, s, rico, anunciar, limpar, retrato, cliqueSeparado } from './ui.js';
import * as E from './estado.js';
import { adaVivo } from './mascote.js';
import { icone } from './icones.js';
import { ligarSons, vozLigada, vozDoBicho } from './sons.js';
import { andarNoMapa } from './caminho.js';
import { telaMissao } from './missao.js';
import { telaRevisao, itensDevidos } from './revisao.js';
import { telaDiagnostico } from './diagnostico.js';
import { telaProjeto } from './projeto.js';
import { telaCertificado } from './certificado.js';
import { calcularConquistas, selo } from './conquistas.js';
import { fecharFoco } from './foco.js';
import { situacao, mundoLiberado, feitasNoMundo, proximaMissao, totalFeitas, dominio } from './progresso.js';
import { iniciarMetricas } from './metricas.js';
import { iniciarConta, botaoConta, usuario, telaDeConsulta } from './conta.js';

const raiz = document.getElementById('app');
const topo = document.getElementById('topo');
let C = null;

// clicar no bicho, em qualquer tela: ele dá um pulinho e fala
document.addEventListener('click', e => {
  const b = e.target.closest?.('.ada-viva');
  if (!b) return;
  if (!document.documentElement.classList.contains('sem-movimento')) b.animate?.([{ transform: 'translateY(0)' }, { transform: 'translateY(-7%)' }, { transform: 'translateY(0)' }], { duration: 420, easing: 'ease-out', composite: 'add' });
  vozDoBicho();
});

const viajante = () => h('span', { class: 'marco-anda', 'aria-hidden': 'true' }, h('img', { src: 'img/ada.webp', alt: '', width: 580, height: 520 })); // quem anda pelo mapa até o mundo da vez
const mundoDaVez = () => { const p = proximaMissao(C); return p ? C.missoes[p].mundo : 0; };
// ---------- ajustes visuais ----------
function aplicarAjustes() {
  const a = E.estado().ajustes;
  ligarSons(a.sons !== false, a.somBicho ?? a.sons !== false); // quem já jogava sem som continua sem som
  document.documentElement.classList.toggle('texto-maior', !!a.textoMaior);
  document.documentElement.classList.toggle('contraste', !!a.contraste);
  const reduz = a.animacoes === false || (a.animacoes == null && matchMedia('(prefers-reduced-motion: reduce)').matches);
  document.documentElement.classList.toggle('sem-movimento', reduz);
}

function abrirAjustes() {
  const voltar = document.activeElement;
  const a = E.estado().ajustes;
  const fechar = () => { dlg.close(); dlg.remove(); voltar?.focus?.(); };
  const alternar = (chave, rot, desc) => {
    const id = `aj-${chave}`;
    const c = h('input', { type: 'checkbox', id, role: 'switch', onchange: () => { if (chave === 'sons') E.ajustar('somBicho', vozLigada()); E.ajustar(chave, c.checked); aplicarAjustes(); if (chave === 'somBicho') vozDoBicho(); } });
    c.checked = chave === 'animacoes' ? !document.documentElement.classList.contains('sem-movimento') : chave === 'somBicho' ? vozLigada() : a[chave] !== false && !!a[chave];
    return h('div', { class: 'aj-linha' }, h('label', { for: id }, rot), c, desc ? h('p', { class: 'small' }, desc) : null);
  };
  let confirmar = false; const separado = cliqueSeparado();
  const apagar = h('button', { type: 'button', class: 'btn perigo', onclick: e => {
    if (!separado(e)) return;
    if (!confirmar) { confirmar = true; apagar.textContent = t('apagarQ'); return; }
    E.limparProgresso(usuario()?.id); anunciar(t('apagado')); fechar(); rota();
  } }, usuario() ? L('Apagar meu progresso neste aparelho e na conta', 'Delete my progress on this device and in the account') : t('apagar'));
  const dlg = h('dialog', { class: 'ajustes', 'aria-labelledby': 'aj-t' },
    h('div', { class: 'aj-cab' }, h('h2', { id: 'aj-t' }, t('ajustes')), h('button', { type: 'button', class: 'botao-icone', 'aria-label': t('fechar'), onclick: fechar }, '✕')),
    h('div', { class: 'aj-linha' }, h('span', { id: 'aj-idioma' }, t('idioma')),
      h('div', { class: 'seg', role: 'group', 'aria-labelledby': 'aj-idioma' }, ['pt', 'en'].map(l => h('button', { type: 'button', 'aria-pressed': String(getLang() === l), onclick: () => { trocarIdioma(l); fechar(); } }, l === 'pt' ? 'Português' : 'English')))),
    alternar('textoMaior', t('textoMaior')), alternar('contraste', t('contraste')), alternar('animacoes', t('animacoes')), alternar('sons', L('Sons do jogo', 'Game sounds')), alternar('somBicho', L('Som do bicho', 'Animal sounds')),
    alternar('metricas', t('metricas'), t('metricasTx')), h('hr'), apagar);
  dlg.addEventListener('cancel', e => { e.preventDefault(); fechar(); });
  document.body.append(dlg);
  dlg.showModal();
}

function trocarIdioma(l) {
  setLang(l, true);
  document.title = t('titulo');
  const u = new URL(location.href); u.searchParams.delete('lang'); history.replaceState(null, '', u);
  rota();
}

// ---------- topo ----------
function montarTopo() {
  limpar(topo).append(h('div', { class: 'topo-in' },
    h('a', { class: 'voltar-cf', href: '/code-fauna/', 'aria-label': t('voltarCf') }, h('span', { 'aria-hidden': 'true' }, '‹'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
    h('a', { class: 'marca', href: '#/' }, 'Ant', h('b', {}, '.api')),
    h('nav', { class: 'topo-acoes', 'aria-label': L('Atalhos', 'Shortcuts') },
      h('button', { type: 'button', class: 'botao-icone idioma', 'aria-label': L('EN · mudar para inglês', 'PT · switch to Portuguese'), onclick: () => trocarIdioma(getLang() === 'pt' ? 'en' : 'pt') }, getLang() === 'pt' ? 'EN' : 'PT'),
      h('button', { type: 'button', class: 'botao-icone', 'aria-label': t('ajustes'), onclick: abrirAjustes }, icone('engrenagem')),
      botaoConta())));
}

const rodape = () => h('footer', { class: 'rodape' },
  h('p', {}, t('rodape')),
  h('p', { class: 'links' }, h('a', { href: '#/', 'aria-current': 'page' }, t('jogoLink')), h('a', { href: 'ementa/' }, t('ementa')), h('a', { href: 'aulas/' }, t('aulasLink')), h('a', { href: '/code-fauna/' }, t('todosJogos')),
    h('a', { href: '/code-fauna/privacidade/' }, t('privacidade')), h('a', { href: '/code-fauna/termos/' }, t('termosUso')), h('a', { href: 'https://github.com/YUCAVALCANTE/ant-api' }, t('codigo')), h('a', { href: 'https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/ant-api.md' }, t('gdd'))),
  // as licenças nunca quebram no hífen ("CC BY-" / "NC-SA 4.0")
  h('p', { class: 'licenca' }, t('licenca').split(/(AGPL-3\.0|CC BY-NC-SA 4\.0)/).map((x, i) => i % 2 ? h('span', { class: 'sem-quebra' }, x) : x)));

// ---------- início: o formigueiro vivo, a placa de entrada, o placar, os atalhos e o mapa das câmaras ----------
function telaInicio() {
  const st = E.estado();
  const prox = proximaMissao(C);
  const nv = E.nivel();
  const novo = !Object.keys(st.missoes).length;
  const vivo = adaVivo({ classe: 'na-cena' });
  setTimeout(() => vivo.reagir('feliz'), 900);
  const cena = h('figure', { class: 'cena' }, h('div', { class: 'cena-in' },
    h('picture', { class: 'cena-quadro' }, h('source', { media: '(max-width: 760px)', srcset: 'img/cena-fundo-cel.webp', width: 860, height: 1000 }), h('img', { class: 'cena-fundo', src: 'img/cena-fundo.webp', width: 1440, height: 860, alt: L('O formigueiro da Colônia Atlas em corte, entre dois vidros, feito de camadas de areia colorida: túneis ligam o portão, o jardim de fungo, a fila, as tarefas, o estoque e a fila morta; o Tico, uma joaninha, explora um túnel; a Dona Ruth, um tatuzinho, descansa no estoque; e a Ada, uma saúva, segura um pedaço de folha no seu ninho.', 'The Atlas Colony anthill in cross-section, between two panes of glass, made of layers of coloured sand: tunnels link the gate, the fungus garden, the queue, the jobs, the store and the dead-letter chamber; Tico, a ladybird, explores a tunnel; Dona Ruth, a woodlouse, rests in the store; and Ada, a leafcutter ant, holds a piece of leaf in her nest.') })),
    vivo.el));
  const proxDef = prox && C.missoes[prox];
  const entrada = h('section', { class: 'entrada placa-areia', 'aria-labelledby': 'titulo' },
    h('p', { class: 'kicker' }, L('Back-end e APIs, do pedido à entrega', 'Back-end and APIs, from request to delivery')),
    h('h1', { id: 'titulo', tabindex: '-1' }, 'Ant', h('span', {}, '.api')),
    h('p', { class: 'slogan' }, L('Construa APIs. Entenda o back‑end.', 'Build APIs. Understand the back end.')),
    h('p', { class: 'lead' }, t('lead')),
    proxDef && !novo ? h('p', { class: 'proxima-missao' }, h('span', {}, t('proximaMissao')), ' ', tx(proxDef.titulo)) : null,
    proxDef ? h('a', { class: 'btn ouro grande', href: `#/missao/${prox}` }, novo ? t('comecar') : t('continuar'))
      : C.projeto && !st.missoes[C.projeto.id]?.concluida ? h('a', { class: 'btn ouro grande', href: '#/projeto' }, t('projeto'))
        : h('a', { class: 'btn ouro grande', href: '#/certificado' }, t('certificado')),
    novo ? h('p', { class: 'small' }, t('primeiraVez'), ' ', h('a', { href: '#/diagnostico' }, t('jaSei'))) : null);
  const meta = st.meta?.porSemana || 0;
  const nivelFrac = nv.prox ? Math.max(0.06, Math.min(1, ((st.xp || 0) - nv.atual) / (nv.prox - nv.atual))) : 1;
  const nivelPilha = h('i');
  nivelPilha.style.height = `${(nivelFrac * 100).toFixed(0)}%`; // pelo CSSOM: a CSP não deixa atributo style
  const placar = h('section', { class: 'placar placa-areia', 'aria-label': L('Seu placar', 'Your score') },
    h('div', { class: 'pote-nivel', 'aria-hidden': 'true' }, h('span', { class: 'pote-vidro' }, nivelPilha)),
    h('dl', {},
      h('div', {}, h('dt', {}, t('xp')), h('dd', {}, String(st.xp || 0))),
      h('div', {}, h('dt', {}, t('nivel')), h('dd', {}, `${nv.n}`, h('small', {}, t(`nivelNome${nv.n}`)))),
      h('div', {}, h('dt', {}, t('sequencia')), h('dd', {}, String(E.sequencia())))),
    h('div', { class: 'meta' }, h('span', { id: 'meta-rot' }, t('meta')),
      h('div', { class: 'seg', role: 'group', 'aria-labelledby': 'meta-rot' }, [2, 3, 5].map(n => h('button', { type: 'button', 'aria-pressed': String(meta === n), onclick: () => { E.definirMeta(meta === n ? 0 : n); rota(); } }, L(`${n} dias`, `${n} days`)))),
      meta ? h('p', { class: 'small' }, t('metaDias', { a: Math.min(E.diasNaSemana(), meta), b: meta })) : null),
    garrafaProgresso());
  const dev = itensDevidos(C).length;
  const conq = calcularConquistas(C, st);
  // atalhos: pequenas câmaras cavadas na areia, cada uma com o seu ícone riscado
  const atalho = (href, ic, rot, sub) => h('li', {}, h('a', { class: 'atalho', href }, h('span', { class: 'atalho-boca', 'aria-hidden': 'true' }, icone(ic)), h('span', { class: 'atalho-tx' }, h('b', {}, rot), h('small', {}, sub))));
  const atalhos = h('nav', { class: 'atalhos', 'aria-label': t('gavetas') }, h('ul', {},
    atalho('#/revisao', 'relogio', t('revisao'), dev ? t('revisaoTx', { n: dev }) : t('revisaoNada')),
    atalho('#/diario', 'pena', t('diario'), t('diarioTx', { n: totalFeitas(C) })),
    atalho('#/conquistas', 'estrela', t('conquistas'), t('conquistasTx', { a: conq.filter(c => c.ganha).length, b: conq.length })),
    atalho('#/diagnostico', 'alvo', t('jaSei'), t('jaSeiTx')),
    atalho('#/certificado', 'folha', t('certificado'), t('certificadoTx', { a: totalFeitas(C), b: C.ordem.length }))));
  limpar(raiz).append(h('div', { class: 'casa' }, cena, h('div', { class: 'casa-faixa' }, entrada, placar), atalhos, mapaFormigueiro(), rodape()));
  requestAnimationFrame(cavarTuneis);
  const vez = proximaMissao(C);
  andarNoMapa(raiz.querySelector('.marco-anda'), [...raiz.querySelectorAll('[data-mundo]')].map(el => ({ id: el.dataset.mundo, el })), String(vez ? C.missoes[vez].mundo : ''));
}

// a garrafa de areia do progresso: deitada, com uma camada por ato (a areia de cada ato enche conforme as missões dele)
function garrafaProgresso() {
  const feitas = totalFeitas(C), total = C.ordem.length;
  const camadas = C.atos.map((a, ai) => {
    const ids = C.mundos.filter(m => m.ato === ai + 1).flatMap(m => m.missoes);
    const f = ids.filter(id => situacao(C, id) === 'concluida').length;
    const areia = h('b');
    areia.style.width = `${Math.round((f / ids.length) * 100)}%`; // pelo CSSOM: a CSP não deixa atributo style
    return h('span', { class: `ga ga-${ai + 1}` }, areia, h('small', {}, h('span', { class: 'ga-ato' }, `${t('ato', { n: '' }).trim()} `), `${ai + 1} · ${f}/${ids.length}`));
  });
  return h('div', { class: 'garrafa' },
    h('p', { class: 'garrafa-tit' }, L('Areia na garrafa', 'Sand in the bottle'), ' ', h('b', {}, L(`${feitas} de ${total} missões`, `${feitas} of ${total} missions`))),
    h('div', { class: 'garrafa-vidro', 'aria-hidden': 'true' }, h('span', { class: 'garrafa-rolha' }), camadas),
    h('p', { class: 'garrafa-prox' }, feitas >= total ? L('Garrafa cheia: as quatro camadas do formigueiro estão completas.', 'Bottle full: all four layers of the anthill are complete.')
      : L(`Cada missão concluída põe mais areia na camada do ato dela.`, `Each mission you finish adds sand to its act's layer.`)));
}

// ---------- o mapa: o formigueiro em corte. Cada ato é uma camada de areia; cada mundo, uma câmara; os túneis
// ligam as câmaras na ordem do curso, descendo em zigue-zague até a câmara do projeto final ----------
function mapaFormigueiro() {
  const projetoFeito = C.projeto && E.estado().missoes[C.projeto.id]?.concluida;
  const tudo = totalFeitas(C) >= C.ordem.length;
  return h('section', { class: 'formigueiro', 'aria-labelledby': 'mapa-t' },
    h('h2', { id: 'mapa-t' }, t('estante')), h('p', { class: 'sub' }, t('estanteTx')),
    h('div', { class: 'corte-mapa' },
      s('svg', { class: 'tuneis', 'aria-hidden': 'true' }),
      C.atos.map((a, ai) => h('section', { class: `estrato ato-${ai + 1}${ai % 2 ? ' volta' : ''}`, 'aria-labelledby': `ato-${ai + 1}` },
        h('h3', { id: `ato-${ai + 1}`, class: 'placa-ato' }, h('span', {}, t('ato', { n: ai + 1 })), ' ', tx(a.nome)),
        h('ul', { class: 'camaras' }, C.mundos.filter(m => m.ato === ai + 1).map(m => camara(m)),
          ai === C.atos.length - 1 && C.projeto ? h('li', { class: `camara final${tudo ? '' : ' travada'}${projetoFeito ? ' completa' : ''}` },
            tudo ? h('a', { href: '#/projeto' }, conteudoCamara(13, L('Projeto final', 'Final project'), tx(C.projeto.titulo), projetoFeito ? 'cheia' : 'aberta', 'balanca', null, null))
              : h('span', { class: 'camara-in', 'aria-disabled': 'true' }, conteudoCamara(13, L('Projeto final', 'Final project'), tx(C.projeto.titulo), 'fechada', 'balanca', null, L('Abre quando todas as missões estiverem concluídas', 'Opens when every mission is complete')))) : null)))));
}

function conteudoCamara(num, nome, tema, estado, ic, folhas, oculto) {
  return [
    h('span', { class: `cm-boca cm-${estado}`, 'aria-hidden': 'true' }, h('img', { src: `img/camara-${estado}.webp`, alt: '', width: 150, height: 104, loading: 'lazy' }), icone(ic), h('span', { class: 'cm-num' }, String(num).padStart(2, '0'))),
    h('span', { class: 'cm-tx' }, h('span', { class: 'cm-nome', ...attrNome() }, nome), h('span', { class: 'cm-tema' }, tema),
      folhas ? h('span', { class: 'cm-folhas', 'aria-hidden': 'true' }, folhas) : null),
    oculto ? h('span', { class: 'visualmente-oculto' }, `. ${oculto}`) : null];
}

function camara(m) {
  const lib = mundoLiberado(C, m);
  const f = feitasNoMundo(m), n = m.missoes.length;
  const estado = !lib ? 'fechada' : f === n ? 'cheia' : 'aberta';
  const folhas = m.missoes.map(id => h('i', { class: `${situacao(C, id) === 'concluida' ? 'cheia' : ''}${C.missoes[id].oficina ? ' oficina' : ''}` }));
  const conteudo = conteudoCamara(m.numero, nomeMundo(m), tx(m.tema), estado, m.icone, folhas, lib ? t('missoesDe', { a: f, b: n }) : t('travado', { n: m.numero - 1 }));
  if (m.numero === mundoDaVez()) conteudo[0].append(viajante());
  return h('li', { class: `camara${lib ? '' : ' travada'}${f === n ? ' completa' : f ? ' meio' : ''}`, 'data-mundo': m.numero },
    lib ? h('a', { href: `#/mundo/${m.numero}` }, conteudo) : h('span', { class: 'camara-in', 'aria-disabled': 'true' }, conteudo));
}

// os túneis: um caminho cavado de uma câmara à seguinte, na ordem do curso. A parede é de húmus, o chão
// fica coberto de folhas quando as duas câmaras estão completas. Redesenha ao mudar o tamanho da tela.
function cavarTuneis() {
  const svg = raiz.querySelector('.tuneis'), palco = raiz.querySelector('.corte-mapa');
  if (!svg || !palco) return;
  const desenhar = () => {
    const base = palco.getBoundingClientRect();
    svg.setAttribute('viewBox', `0 0 ${base.width} ${base.height}`);
    svg.replaceChildren();
    const bocas = [...palco.querySelectorAll('.cm-boca')].map(e => {
      const r = e.getBoundingClientRect(), li = e.closest('.camara'), t = li.querySelector('.cm-tx').getBoundingClientRect();
      return { x: r.left - base.left + r.width / 2, y: r.top - base.top + r.height * .55, w: r.width, h: r.height, cheia: li.classList.contains('completa'), aberta: !li.classList.contains('travada'),
        nomeEmbaixo: t.top >= r.bottom - 8, meioNome: t.width / 2 };
    });
    for (let i = 0; i + 1 < bocas.length; i++) {
      const a = bocas[i], b = bocas[i + 1];
      let d;
      if (Math.abs(a.y - b.y) < a.h * .6) {
        // mesma camada: sai pela lateral e entra pela lateral, com uma barriga para baixo
        const sg = b.x > a.x ? 1 : -1, x1 = a.x + sg * a.w * .42, x2 = b.x - sg * b.w * .42, meio = (x1 + x2) / 2;
        d = `M${x1},${a.y} C${meio},${a.y + 26} ${meio},${b.y + 26} ${x2},${b.y}`;
      } else if (a.nomeEmbaixo) {
        // desce para a camada de baixo com o nome embaixo da câmara: sai pela lateral de fora, corre pela margem
        // (ao lado do nome, sem passar por cima dele) e entra pelo teto da câmara seguinte
        const sg = a.x > base.width / 2 ? 1 : -1, y2 = b.y - b.h * .5;
        const xs = Math.max(22, Math.min(base.width - 22, a.x + sg * (Math.max(a.w * .5, a.meioNome) + 34)));
        d = `M${a.x + sg * a.w * .42},${a.y} C${xs},${a.y} ${xs},${a.y} ${xs},${a.y + 46} L${xs},${y2 - 70} C${xs},${y2 - 22} ${b.x},${y2 - 46} ${b.x},${y2}`;
      } else {
        // desce para a camada de baixo: sai pelo fundo da câmara e entra pelo teto da seguinte
        const y1 = a.y + a.h * .36, y2 = b.y - b.h * .5, dy = (y2 - y1) / 2;
        d = `M${a.x},${y1} C${a.x},${y1 + dy} ${b.x},${y2 - dy} ${b.x},${y2}`;
      }
      const estado = a.cheia && b.cheia ? ' cheio' : a.aberta && b.aberta ? ' aberto' : '';
      svg.append(s('path', { d, class: `tunel-parede${estado}` }), s('path', { d, class: `tunel-vao${estado}` }), s('path', { d, class: `tunel-chao${estado}` }));
    }
  };
  desenhar();
  if (!cavarTuneis.ouvindo) { cavarTuneis.ouvindo = true; addEventListener('resize', () => requestAnimationFrame(() => { if (raiz.querySelector('.tuneis')) cavarTuneis(); })); }
  raiz.querySelectorAll('.cm-boca img').forEach(img => { if (!img.complete) img.addEventListener('load', desenhar, { once: true }); });
  document.fonts?.ready?.then(desenhar);
}

// ---------- um mundo: a câmara aberta em corte, com as missões guardadas como folhas ----------
function telaMundo(n) {
  const m = C.mundos[n - 1];
  if (!m || !mundoLiberado(C, m)) { if (m) aindaFechada(); location.replace('#/'); return; }
  const ato = C.atos[m.ato - 1];
  const vivo = adaVivo({ classe: 'no-mundo' });
  const tudo = m.missoes.every(id => situacao(C, id) === 'concluida');
  if (tudo) setTimeout(() => vivo.reagir('feliz'), 700);
  limpar(raiz).append(h('div', { class: 'volume subsolo' },
    h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('div', { class: `mundo-aberto ato-${m.ato}` },
      h('section', { class: 'mundo-cab placa-areia' },
        h('span', { class: `mundo-boca cm-${tudo ? 'cheia' : 'aberta'}`, 'aria-hidden': 'true' }, h('img', { src: `img/camara-${tudo ? 'cheia' : 'aberta'}.webp`, alt: '', width: 150, height: 104 }), icone(m.icone)),
        h('div', { class: 'mundo-tit' },
          h('p', { class: 'kicker' }, `${t('ato', { n: m.ato })} · ${tx(ato.nome)} · ${t('mundo', { n: m.numero })}`),
          h('h1', { tabindex: '-1' }, h('span', attrNome(), nomeMundo(m)), h('small', {}, tx(m.tema))),
          rico(m.missao, 'p', { class: 'lead' }))),
      h('section', { class: 'mundo-missoes', 'aria-labelledby': 'sum-t' },
        h('h2', { id: 'sum-t', class: 'visualmente-oculto' }, t('sumario')),
        h('ol', { class: 'sumario' }, m.missoes.map((id, i) => {
          const mi = C.missoes[id], sit = situacao(C, id);
          const d = dominio(C, id);
          return h('li', { class: `cap ${sit}${mi.oficina ? ' de-oficina' : ''}` },
            h('span', { class: 'cap-folha', 'aria-hidden': 'true' }, h('img', { src: `img/folha-${sit === 'concluida' ? 'cheia' : 'vazia'}.webp`, alt: '', width: 72, height: 72 }), h('b', {}, String(i + 1))),
            h('div', { class: 'cap-tx' },
              h('p', { class: 'cap-tit' }, tx(mi.titulo), mi.oficina ? h('span', { class: 'tag' }, L('Oficina', 'Workshop'), h('span', { class: 'tag-mais' }, L(': você escreve o código', ': you write the code'))) : null, mi.desafio ? h('span', { class: 'tag' }, t('desafioAto')) : null),
              h('p', { class: 'cap-sit' }, t(sit === 'travada' ? 'nova' : sit), d ? ` · ${t('fimNivel', { n: t(`nivel${d}`) })}` : '')),
            sit === 'travada' ? h('span', { class: 'cap-trava' }, L('Depois da anterior', 'After the previous one'))
              : h('a', { class: `btn ${sit === 'concluida' ? 'couro' : 'ouro'} mini`, href: `#/missao/${id}`, 'aria-label': `${t(sit === 'concluida' ? 'jogarDeNovo' : sit === 'emAndamento' ? 'retomar' : 'jogar')}: ${tx(mi.titulo)}` },
                t(sit === 'concluida' ? 'jogarDeNovo' : sit === 'emAndamento' ? 'retomar' : 'jogar')));
        }))),
      h('div', { class: 'mundo-chao' },
        h('section', { class: 'mundo-sabe placa-areia' }, h('h2', {}, t('vaiSaber')), rico(m.sabe)),
        h('div', { class: 'toca-ada' }, vivo.el))),
    rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- diário: as regras das missões concluídas, riscadas na parede de cada câmara ----------
function telaDiario() {
  const feitas = C.ordem.filter(id => E.estado().missoes[id]?.concluida);
  limpar(raiz).append(h('div', { class: 'volume subsolo' },
    h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('article', { class: 'diario' }, h('h1', { tabindex: '-1' }, t('diario')),
      h('p', { class: 'sub' }, L('Cada missão concluída deixa a sua regra riscada na parede da câmara do mundo.', 'Each mission you complete leaves its rule scratched on the wall of that world\'s chamber.')),
      feitas.length ? h('div', { class: 'placas' }, C.mundos.filter(m => m.missoes.some(id => feitas.includes(id))).flatMap((m, i) => [i ? h('div', { class: `rasgo-placa ato-${m.ato}`, 'aria-hidden': 'true' }) : null, h('section', { class: `placa placa-areia ato-${m.ato}` },
        h('span', { class: 'placa-icone', 'aria-hidden': 'true' }, icone(m.icone)),
        h('h2', {}, h('span', { class: 'placa-n' }, String(m.numero).padStart(2, '0')), ' ', h('span', attrNome(), nomeMundo(m)), h('small', {}, tx(m.tema))),
        h('ul', {}, m.missoes.filter(id => feitas.includes(id)).map(id => h('li', {}, h('b', {}, tx(C.missoes[id].titulo)), rico(C.missoes[id].regra, 'span')))))]))
        : h('div', { class: 'vazio placa-areia' }, h('img', { src: 'img/retrato-ada.webp', alt: '', width: 72, height: 72 }),
          h('p', {}, L('O diário ainda está vazio. Cada missão concluída deixa aqui a sua regra.', 'The journal is still empty. Each mission you complete leaves its rule here.')))),
    chaoComAda(feitas.length ? 'feliz' : 'pensa'),
    rodape()));
  raiz.querySelector('h1').focus();
}

// a Ada no chão do fim da página (diário e selos); reage ao que você já fez ali, quando você chega até ela
function chaoComAda(estado) {
  const vivo = adaVivo({ classe: 'no-chao' });
  if (estado && 'IntersectionObserver' in window) {
    const ob = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { ob.disconnect(); setTimeout(() => vivo.reagir(estado), 300); } }, { threshold: .6 });
    ob.observe(vivo.el);
  }
  return h('div', { class: 'chao-ada' }, h('div', { class: 'toca-ada' }, vivo.el));
}

// ---------- conquistas: selos de argila na parede; ganham cor quando você conquista ----------
function telaConquistas() {
  const lista = calcularConquistas(C, E.estado());
  const n = lista.filter(c => c.ganha).length;
  limpar(raiz).append(h('div', { class: 'volume subsolo' },
    h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('article', { class: 'selos-pag' }, h('h1', { tabindex: '-1' }, t('conquistas')),
      h('p', { class: 'sub' }, L(`Selos por coisas que o jogo consegue ver você fazer. Não liberam nada: só ganham cor na parede. ${n} de ${lista.length} conquistados.`, `Seals for things the game can see you do. They unlock nothing: they just get their colour on the wall. ${n} of ${lista.length} earned.`)),
      h('ul', { class: 'selos' }, lista.map(c => h('li', { class: c.ganha ? 'ganho' : '' }, selo(c, c.ganha),
        h('p', { class: 'selo-nome' }, L(c.nome.pt, c.nome.en)), h('p', { class: 'small' }, L(c.desc.pt, c.desc.en)),
        h('p', { class: 'selo-prog' }, c.ganha ? L('Conquistado', 'Earned') : `${c.a}/${c.b}`))))),
    chaoComAda(n ? 'feliz' : null),
    rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- roteador ----------
function rota() {
  if (!C) return;
  document.querySelectorAll('dialog[open]').forEach(d => { if (!d.classList.contains('ajustes')) return; });
  const [, tela, arg] = (location.hash || '#/').replace(/^#/, '').split('/');
  fecharFoco();
  montarTopo();
  document.title = t('titulo');
  if (tela === 'missao') telaMissao(C, raiz, arg);
  else if (tela === 'mundo') telaMundo(+arg);
  else if (tela === 'revisao') telaRevisao(C, raiz);
  else if (tela === 'diagnostico') telaDiagnostico(C, raiz, arg ? +arg : null);
  else if (tela === 'projeto') telaProjeto(C, raiz);
  else if (tela === 'diario') telaDiario();
  else if (tela === 'conquistas') telaConquistas();
  else if (tela === 'certificado') { limpar(raiz); telaCertificado(C, raiz); raiz.querySelector('h1')?.focus(); }
  else { telaInicio(); if (rota.vezes++) raiz.querySelector('h1')?.focus(); else scrollTo(0, 0); }
}
rota.vezes = 0;

async function iniciar() {
  E.carregar();
  setLang(idiomaInicial());
  aplicarAjustes();
  matchMedia('(prefers-reduced-motion: reduce)').addEventListener?.('change', aplicarAjustes);
  try {
    const r = await fetch('conteudo/jogo.json?v=1');
    C = await r.json();
  } catch {
    limpar(raiz).append(h('p', { class: 'erro-carga' }, t('erroCarregar')));
    return;
  }
  addEventListener('hashchange', rota);
  iniciarMetricas();
  rota();
  if (!E.armazenamentoOk()) anunciar(t('semArmazenamento'));
  const aoMudarConta = () => { if (!document.body.classList.contains('em-foco')) rota(); else montarTopo(); };
  // Chegou progresso da conta ou de outra aba: a tela não é refeita por baixo de quem está respondendo, escrevendo ou navegando nela.
  let quem = usuario()?.id;
  const semAtrapalhar = () => {
    const trocou = quem !== usuario()?.id, foco = document.activeElement, campos = 'input, textarea, select, [contenteditable="true"]';
    quem = usuario()?.id;
    const ocupada = raiz.contains(foco) && (trocou ? foco.matches(campos) : foco !== raiz && !foco.matches('h1'));
    if (ocupada || (!trocou && (!telaDeConsulta() || raiz.querySelector('input[type="text"], textarea, [contenteditable="true"]')))) { montarTopo(); return; }
    const y = scrollY; aoMudarConta(); if (!trocou) scrollTo(0, y);
  };
  E.quandoVierDeFora(() => { aplicarAjustes(); semAtrapalhar(); });
  iniciarConta(semAtrapalhar);
}
iniciar();
