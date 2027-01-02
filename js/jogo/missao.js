// Ant.api: uma missão inteira em tela focada.
// Abertura (o caso e a ideia) → etapas → caso novo (transferência) → regra para o diário → resultado.
import { aindaFechada } from './cuidados.js';
import { t, tx, L, nomeMundo, attrNome } from './i18n.js';
import { h, rico, fala, anunciar, limpar } from './ui.js';
import * as E from './estado.js';
import { abrirFoco } from './foco.js';
import { montarExercicio, contexto } from './exercicios.js';
import { adaVivo } from './mascote.js';
import { som, vozDoBicho } from './sons.js';
import { ev } from './metricas.js';
import { dominio, liberada } from './progresso.js';
import { idsGanhas, novasDesde, avisoNovas } from './conquistas.js';

const XP_ETAPA = 10, XP_TRANSF = 20, XP_MISSAO = 25;
const FALAS_OK = [() => L('Mais uma folha para o jardim.', 'One more leaf for the garden.'), () => L('Minhas antenas subiram!', 'My antennae went up!'),
  () => L('A colônia agradece.', 'The colony thanks you.'), () => L('Folha cortada, folha levada.', 'Leaf cut, leaf carried.')];
let acertos = 0;
// tira o "Isso:" / "Isso." do começo do porquê (o título do retorno já comemora)
function semIsso(o) {
  const tira = v => String(v).replace(/^(Isso|That's it|Yes)[:.!]\s*/i, '').replace(/^./, c => c.toUpperCase());
  return typeof o === 'object' && o ? Object.fromEntries(Object.entries(o).map(([k, v]) => [k, tira(v)])) : tira(o);
}

// Nas perguntas de resposta pronta, chutar até acertar não dá a marca máxima. Onde se monta, roda ou escreve, tentar faz parte e não conta.
const RESPOSTA = ['escolha', 'multipla', 'classificar', 'ordenar', 'numero'];

export function telaMissao(C, raiz, id) {
  const mi = C.missoes[id];
  if (!mi || !liberada(C, id)) { if (mi) aindaFechada(); location.replace('#/'); return; }
  const mundo = C.mundos[mi.mundo - 1];
  const posNoMundo = mundo.missoes.indexOf(id) + 1;
  const reg = E.missao(id);
  const passos = ['abertura', ...mi.etapas.map((_, i) => i), 'transf', 'regra'];
  const total = passos.length;
  let passo = Math.min(reg.passo || 0, total - 1);
  const retomou = passo > 0;
  const ganhasAntes = idsGanhas(C, E.estado());
  let xpGanho = 0;
  const F = abrirFoco(raiz, {});
  const vivo = adaVivo({ classe: 'no-palco' });
  const reagir = tipo => vivo.reagir(tipo);
  const balao = h('div', { class: 'balao', role: 'status' });
  // ao lado: quem apresenta o caso (Tico ou Dona Ruth), de corpo inteiro, na sua câmara; nas perguntas, as palavras do caso
  const quem = mi.quem === 'ruth' ? 'ruth' : 'tico';
  const figura = h('div', { class: `figura figura-${quem}`, 'aria-hidden': 'true' },
    h('img', quem === 'ruth' ? { src: 'img/ruth.webp', alt: '', width: 205, height: 100 } : { src: 'img/tico.webp', alt: '', width: 190, height: 110 }));
  const etiquetas = h('div', { class: 'etiquetas', role: 'region', tabindex: '0', 'aria-label': L('Palavras do caso', 'Words in this case') });
  // as palavras do caso ao lado da pergunta: só as que aparecem no que a etapa mostra (enunciado, contexto e opções)
  const sem = x => String(x).normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const textoDa = ex => sem([ex.enunciado, ex.apoio, ex.rotulo, ex.contexto, (ex.opcoes || []).map(o => o.texto), ex.itens, ex.categorias]
    .flat(Infinity).filter(Boolean).map(v => typeof v === 'object' ? JSON.stringify(v) : tx(v)).join(' '));
  // palavras de apoio do caso que não estão na lista da missão (cabeçalhos que a pergunta usa para a conta)
  const APOIO = [{ t: 'Date', d: { pt: 'Quando o servidor gerou a resposta, pelo relógio dele. É a referência para um `Retry-After` em forma de data.', en: 'When the server produced the response, by its own clock. It is the reference for a `Retry-After` given as a date.' } }];
  const temPalavra = (texto, tm) => new RegExp(`(^|[^a-z0-9-])${sem(tx(tm.t)).replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}($|[^a-z0-9-])`).test(texto);
  const notaTermos = ex => {
    limpar(etiquetas);
    if (!ex || !(mi.termos || []).length) return;
    // primeiro as palavras de que a pergunta depende (enunciado, opções, dicas); só sem nenhuma, as que aparecem no contexto
    const foco = sem([ex.enunciado, ex.apoio, ex.rotulo, (ex.opcoes || []).map(o => o.texto), ex.itens, ex.categorias, ex.pistas, ex.dicaErro]
      .flat(Infinity).filter(Boolean).map(v => typeof v === 'object' ? JSON.stringify(v) : tx(v)).join(' '));
    const ordem = tm => { const i = foco.search(new RegExp(sem(tx(tm.t)).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'))); return i < 0 ? 1e9 : i; };
    let citados = [...mi.termos, ...APOIO].filter(tm => temPalavra(foco, tm)).sort((a, b) => ordem(a) - ordem(b));
    if (!citados.length) { const texto = textoDa(ex); citados = mi.termos.filter(tm => texto.includes(sem(tx(tm.t)))); }
    if (!citados.length) return;
    etiquetas.append(h('p', { class: 'nota-tit' }, L('Palavras do caso', 'Words in this case')),
      h('dl', { class: 'nota-termos' }, citados.slice(0, 3).map(tm => h('div', { class: 'etiqueta' }, h('dt', {}, tx(tm.t)), h('dd', {}, rico(tm.d, 'span'))))));
  };
  F.lado.append(figura, etiquetas);
  F.ada(vivo, balao);
  // a bancada e a oficina avisam quando os testes rodam: a Ada comemora ou pensa junto
  F.corpo.addEventListener('testes-rodaram', e => {
    if (e.detail.ok) { dizer(L('Todos passaram! Aperte Verificar.', 'They all passed! Press Check.')); reagir('feliz'); }
    else { dizer(L('Algum teste falhou. Leia o pedido e a resposta dele: o que o outro lado esperava?', 'A test failed. Read its request and response: what did the other side expect?')); reagir('pensa'); }
  });
  ev('licao_inicio', { licao: id });

  const kicker = extra => h('p', { class: 'kicker' }, `${t('mundo', { n: mundo.numero })} · `, h('span', attrNome(), nomeMundo(mundo)), ` · ${posNoMundo}/${mundo.missoes.length}${extra ? ` · ${extra}` : ''}`);
  const dizer = (txt, abrir) => { if (abrir) balao.dataset.abrir = '1'; limpar(balao).append(typeof txt === 'string' ? h('p', {}, txt) : rico(txt)); };
  const botao = (rot, cls, fn, attrs = {}) => h('button', { type: 'button', class: `btn ${cls || ''}`, onclick: fn, ...attrs }, rot);

  function ir(n) {
    passo = n;
    F.piso.querySelector('.certeza')?.remove();
    E.salvarPasso(id, Math.min(passo, total - 1));
    F.progresso(passo / total);
    som.pagina();
    const p = passos[passo];
    if (p === 'abertura') return abertura();
    if (p === 'transf') return exercicio(mi.transf, true);
    if (p === 'regra') return regra();
    return exercicio(mi.etapas[p], false, p);
  }
  function focarTitulo() { const t1 = F.corpo.querySelector('h1'); if (t1) { t1.focus({ preventScroll: true }); scrollTo({ top: 0 }); } }

  function abertura() {
    notaTermos(false);
    limpar(F.corpo).append(
      kicker(mi.desafio ? t('desafioAto') : ''),
      h('h1', { tabindex: '-1' }, tx(mi.titulo)),
      fala(mi.quem || 'ada', rico(mi.abertura)),
      h('section', { class: 'ideia' }, h('h2', {}, t('ideia')), rico(mi.ideia)),
      mi.termos?.length ? h('section', { class: 'termos' }, h('h2', {}, t('termos')),
        h('dl', {}, mi.termos.map(x => h('div', { class: 'termo' }, h('dt', {}, tx(x.t)), h('dd', {}, rico(x.d, 'span')))))) : null);
    dizer(retomou && passo === 0 ? t('retomando') : L('Leia o caso com calma. Depois é com você.', 'Read the case calmly. Then it\'s your turn.'));
    limpar(F.botoes).append(botao(t('comecarMissao'), 'ouro', () => ir(1)));
    focarTitulo();
  }

  function exercicio(ex, transf, indice) {
    notaTermos(ex);
    reagir(null);
    const x = montarExercicio(ex);
    const retorno = h('div', { class: 'retorno', hidden: true });
    let chutes = 0, pista = 0, demo = false, resolvido = false, certeza = null;
    const npistas = (ex.pistas || []).length;
    const certezaEl = (!transf && indice === 0) ? h('fieldset', { class: 'certeza' }, h('legend', {}, h('span', { class: 'rot-longo' }, t('certeza')), h('span', { class: 'rot-curto' }, t('certezaCurto'))),
      ...[1, 2, 3].map(n => { const idc = `cz-${n}`; const r = h('input', { type: 'radio', name: 'certeza', id: idc, value: String(n), class: 'visualmente-oculto', onchange: () => { certeza = n; } }); return h('label', { for: idc, class: 'cz' }, r, h('span', { class: 'rot-longo' }, t(`certeza${n}`)), h('span', { class: 'rot-curto' }, t(`certeza${n}c`))); })) : null;
    // o pedido da oficina é um texto longo: vai em letra de corpo e, no celular, recolhido em poucas linhas (abre num toque)
    const longo = ex.tipo === 'oficina';
    const titulo = rico(ex.enunciado, 'h1', { tabindex: '-1', class: longo ? 'enunciado-longo' : null, id: longo ? `enun-${id}` : null });
    const lerTudo = longo ? h('button', { type: 'button', class: 'ler-tudo', 'aria-expanded': 'false', 'aria-controls': `enun-${id}`, onclick: () => {
      const aberto = titulo.classList.toggle('aberto');
      lerTudo.setAttribute('aria-expanded', String(aberto));
      lerTudo.textContent = aberto ? L('Recolher', 'Collapse') : L('Ler tudo', 'Read all');
    } }, L('Ler tudo', 'Read all')) : null;
    limpar(F.corpo).append(
      transf ? h('p', { class: 'kicker' }, t('casoNovo')) : kicker(L(`passo\u00a0${indice + 1}\u00a0de\u00a0${mi.etapas.length}`, `step\u00a0${indice + 1}\u00a0of\u00a0${mi.etapas.length}`)),
      titulo,
      lerTudo,
      transf ? h('p', { class: 'sub' }, t('casoNovoTx')) : null,
      ex.apoio ? rico(ex.apoio, 'p', { class: 'apoio' }) : null,
      (ex.contexto || []).map(contexto),
      x.el, retorno);
    dizer(ex.fala || (transf ? L('Caso novo. Mesma ideia, outro lugar.', 'New case. Same idea, different place.') : ex.tipo === 'oficina' ? L('Escreva a função e rode os testes quantas vezes quiser. O jogo confere pelo que ela responde.', 'Write the function and run the tests as many times as you like. The game checks what it responds.') : ex.tipo === 'bancada' ? L('Mexa nas escolhas e rode os testes. Dá para rodar quantas vezes quiser.', 'Change the choices and run the tests. You can run them as many times as you like.') : L('Escolha com calma; dá para tentar de novo.', 'Take your time; you can try again.')));

    const bDica = botao(t('pedirDica'), 'couro', () => {
      if (pista < npistas) {
        pista++;
        dizer(ex.pistas[pista - 1], true);
        bDica.textContent = pista < npistas ? `${t('pedirDica')} (${pista + 1}/${npistas + 1})` : t('exemplo');
        reagir('pensa');
      } else {
        demo = true;
        balao.dataset.abrir = '1';
        limpar(balao).append(h('p', { class: 'balao-tit' }, t('exemplo')), rico(ex.explica));
        x.exemplo?.();
        bDica.disabled = true;
      }
      anunciar(balao.textContent);
    });
    const bVer = botao(t('verificar'), 'ouro', conferir);
    limpar(F.botoes).append(bDica, bVer);
    // a pergunta de certeza fica junto do Verificar, no piso (sempre à vista antes de verificar); no celular, com rótulos curtos
    if (certezaEl) F.piso.insertBefore(certezaEl, F.botoes);
    focarTitulo();

    function conferir() {
      if (resolvido) return;
      const r = x.conferir();
      retorno.hidden = false;
      if (r.vazio) { limpar(retorno).append(h('p', { class: 'retorno-tit' }, r.vazio)); retorno.className = 'retorno aviso'; retorno.setAttribute('role', 'status'); anunciar(r.vazio); return; }
      // a pergunta de certeza é "antes de verificar": depois do primeiro Verificar sem marcar nada, ela sai
      if (certezaEl && !certeza) certezaEl.hidden = true;
      const chave = `${id}.${transf ? 'T' : indice + 1}`;
      ev('resposta', { licao: id, exercicio: chave, acertou: !!r.ok, detalhe: r.detalhe });
      if (!transf && indice === 0 && certeza) E.registrarPrevisao(id, 0, { certeza, acertou: !!r.ok });
      if (r.ok) {
        resolvido = true;
        x.travar();
        // depois de acertar, a certeza fica marcada e travada; se a pessoa não escolheu, o bloco sai
        if (certezaEl) { if (certeza) certezaEl.querySelectorAll('input').forEach(i => { i.disabled = true; }); else certezaEl.hidden = true; }
        const primeira = transf ? !reg.transf : !reg.etapas[indice];
        E.registrarEtapa(id, indice, { pista, demo, transf, erro: chutes });
        if (primeira) { const g = (transf ? XP_TRANSF : XP_ETAPA) / (demo ? 2 : 1); xpGanho += g; E.ganharXp(g); }
        retorno.className = 'retorno ok'; retorno.setAttribute('role', 'status');
        // o título do acerto varia, e o "Isso:" do começo do porquê sai (senão a tela diz "Isso!" duas vezes)
        const tituloOk = t('certo').split('|')[(acertos++) % t('certo').split('|').length];
        limpar(retorno).append(h('p', { class: 'retorno-tit' }, tituloOk),
          certeza === 3 && !transf && indice === 0 ? h('p', { class: 'calibra' }, t('calibrou')) : null,
          r.porque ? rico(semIsso(r.porque)) : null, rico(ex.explica));
        dizer(ex.falaOk || FALAS_OK[acertos % FALAS_OK.length]());
        reagir('feliz'); som.certo();
        limpar(F.botoes).append(botao(t('seguir'), 'ouro', () => ir(passo + 1)));
        F.botoes.querySelector('button').focus();
        mostrarRetorno(retorno);
        anunciar(retorno.textContent);
      } else {
        if (RESPOSTA.includes(ex.tipo)) chutes++;
        if (r.porque || r.msg) E.registrarErro(id, r.detalhe || '');
        retorno.className = 'retorno nao'; retorno.setAttribute('role', 'alert');
        limpar(retorno).append(h('p', { class: 'retorno-tit' }, r.quase ? t('quase') : t('ainda')),
          certeza === 3 && !transf && indice === 0 ? h('p', { class: 'calibra' }, t('surpresa')) : null,
          r.porque ? rico(r.porque) : null, r.msg ? h('p', {}, r.msg) : null,
          h('p', { class: 'small' }, L('Ajuste e verifique de novo, ou peça uma dica.', 'Adjust and check again, or get a hint.')));
        reagir('murcha'); som.erro();
        mostrarRetorno(retorno);
        if (!(pista === 0 && npistas)) dizer(L('Minhas antenas caíram… Releia o retorno e tente de novo.', 'My antennae drooped… Read the feedback and try again.'));
        if (pista === 0 && npistas) dizer(ex.pistas[0], true), pista = 1, bDica.textContent = pista < npistas ? `${t('pedirDica')} (${pista + 1}/${npistas + 1})` : t('exemplo');
      }
    }
  }

  // no celular, o retorno e a Ada ficam abaixo da pergunta: rola até eles, acima do piso de botões
  function mostrarRetorno(el) {
    el.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  }

  function regra() {
    notaTermos(null);
    limpar(F.corpo).append(kicker(), h('h1', { tabindex: '-1' }, t('regraDiario')),
      h('div', { class: 'lamina-regra' }, h('p', { class: 'lr-tit' }, tx(mi.titulo)), rico(mi.regra, 'p', { class: 'lr-regra' })));
    dizer(L('Essa vai para o diário. Você vai precisar dela.', 'This one goes in the journal. You\'ll need it.'));
    reagir('feliz');
    limpar(F.botoes).append(botao(L('Anotar e concluir', 'Write it down and finish'), 'ouro', concluir));
    focarTitulo();
  }

  function concluir() {
    const primeira = !E.estado().missoes[id]?.concluida;
    E.concluirMissao(id);
    if (primeira) { xpGanho += XP_MISSAO; E.ganharXp(XP_MISSAO); }
    ev('licao_fim', { licao: id });
    F.progresso(1);
    som.fim();
    setTimeout(() => { if (F.corpo.isConnected && F.corpo.querySelector('.fim')) vozDoBicho(); }, 2100); // depois da música, o bicho comemora
    const d = dominio(C, id);
    const novas = novasDesde(C, E.estado(), ganhasAntes);
    const idx = C.ordem.indexOf(id);
    const prox = C.ordem[idx + 1];
    const projetoAberto = !prox && C.projeto;
    limpar(F.corpo).append(h('div', { class: 'fim' },
      h('p', { class: 'kicker' }, tx(mi.titulo)),
      h('h1', { tabindex: '-1' }, t('fimTitulo')),
      h('div', { class: 'selo-fim', 'aria-hidden': 'true' }, h('span', {}, '✓')),
      h('p', { class: 'fim-xp' }, xpGanho ? t('fimXp', { n: xpGanho }) : L('Sem XP novo: esta você já tinha feito.', 'No new XP: you had done this one before.')),
      h('p', { class: 'fim-nivel' }, t('fimNivel', { n: t(`nivel${d}`) })),
      h('p', { class: 'small' }, t(`nivelExp${d}`)),
      avisoNovas(novas)));
    dizer(L('Mais uma câmara funcionando na colônia.', 'One more chamber working in the colony.'));
    reagir('feliz');
    // no celular os rótulos encurtam ("Formigueiro", "Próxima") para caber nas pílulas do piso
    const rotulo = (longo, curto) => [h('span', { class: 'rot-longo' }, longo), h('span', { class: 'rot-curto' }, curto)];
    limpar(F.botoes).append(
      botao(rotulo(t('paraEstante'), t('paraEstanteCurto')), 'couro', () => { location.hash = '#/'; }),
      prox ? botao(rotulo(t('proxima'), t('proximaCurto')), 'ouro', () => { location.hash = `#/missao/${prox}`; }) : projetoAberto ? botao(t('projeto'), 'ouro', () => { location.hash = '#/projeto'; }) : null);
    focarTitulo();
    anunciar(`${t('fimTitulo')}. ${xpGanho ? t('fimXp', { n: xpGanho }) : ''}`);
  }

  ir(passo);
}
