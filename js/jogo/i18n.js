// Ant.api: textos fixos da interface em PT e EN. tx() lê os textos {pt, en} do conteúdo.
const CHAVE_IDIOMA = 'code-fauna-idioma';
let lang = 'pt';
export const getLang = () => lang;
export function setLang(l, guardar = false) {
  lang = l === 'en' ? 'en' : 'pt';
  document.documentElement.lang = lang === 'en' ? 'en' : 'pt-BR';
  if (guardar) { try { localStorage.setItem(CHAVE_IDIOMA, lang); } catch { /* sem armazenamento */ } }
}
// Idioma: ?lang= na URL, depois o escolhido em qualquer jogo da Code Fauna, depois o do navegador.
export function idiomaInicial() {
  const q = new URLSearchParams(location.search).get('lang');
  if (q === 'en' || q === 'pt') return q;
  try { const g = localStorage.getItem(CHAVE_IDIOMA); if (g === 'en' || g === 'pt') return g; } catch { /* nada */ }
  return /^pt/i.test(navigator.language || 'pt') ? 'pt' : 'en';
}
export const tx = o => o == null ? '' : typeof o === 'string' ? o : (o[lang] ?? o.pt ?? '');
export const L = (pt, en) => lang === 'en' ? en : pt;
// nome do mundo no idioma do jogo (em PT, o mesmo da ementa); o atributo lang só quando o nome está em inglês
export const nomeMundo = m => tx(m.nome);
export const attrNome = () => lang === 'en' ? { lang: 'en' } : {};

const T = {
  pt: {
    titulo: 'Curso de back-end e APIs grátis, jogando · Ant.api',
    voltarCf: 'Voltar para a Code Fauna', ajustes: 'Ajustes', fechar: 'Fechar', idioma: 'Idioma', inicio: 'Início',
    lead: 'Na Colônia Atlas, cada câmara do formigueiro é um serviço e cada túnel, uma chamada. Com a Ada, você atende os pedidos das estações vizinhas: lê o HTTP, escreve o contrato, valida, guarda sem duplicar, protege, coloca na fila, assina os avisos e entrega sem quebrar quem já usa.',
    comecar: 'Começar a jornada', continuar: 'Continuar', continuarMissao: 'Continuar: {m}', proximaMissao: 'Próxima missão:', primeiraVez: 'A primeira missão leva um minuto.',
    xp: 'XP', nivel: 'Nível', sequencia: 'Dias seguidos', meta: 'Meta da semana', metaDias: '{a} de {b} dias', semMeta: 'Definir meta',
    estante: 'O formigueiro', estanteTx: 'Cada mundo é uma câmara, em quatro camadas de areia. Cada câmara tem três missões: duas de bancada e uma oficina em que você escreve o código. Ao concluir, a câmara se enche de folhas.',
    ato: 'Ato {n}', mundo: 'Mundo {n}', missoesDe: '{a} de {b} missões', travado: 'Conclua o mundo {n} para abrir', aberto: 'Aberto', completo: 'Completo',
    gavetas: 'Atalhos da colônia', revisao: 'Revisão', revisaoTx: '{n} cartões para hoje', revisaoNada: 'Nada para hoje', diario: 'Diário de regras', diarioTx: '{n} regras anotadas',
    conquistas: 'Conquistas', conquistasTx: '{a} de {b} selos', certificado: 'Certificado', certificadoTx: '{a} de {b} missões', jaSei: 'Já sei um pouco', jaSeiTx: 'Teste rápido por ato',
    projeto: 'Projeto final', projetoTx: 'O plano da API pública',
    sumario: 'Sumário', vaiSaber: 'Ao fim deste mundo você sabe', desafioAto: 'Desafio do ato', nova: 'Nova', emAndamento: 'Em andamento', concluida: 'Concluída', pulada: 'Liberada pelo teste',
    jogar: 'Jogar', jogarDeNovo: 'Jogar de novo', retomar: 'Retomar', voltarEstante: 'Voltar ao formigueiro',
    passo: 'Passo {a} de {b}', verificar: 'Verificar', seguir: 'Seguir', pedirDica: 'Pedir dica', dicaN: 'Dica {a} de {b}', exemplo: 'Ver o raciocínio', comecarMissao: 'Começar a missão',
    certo: 'Certo!|Acertou!|Na mosca!|É isso aí!', quase: 'Quase', ainda: 'Ainda não', escolhaUma: 'Escolha uma opção antes de verificar.', escolhaAlgo: 'Marque pelo menos uma opção.', classifiqueTodos: 'Escolha um grupo para cada item.', preenchaTudo: 'Preencha todas as células.', digiteNumero: 'Escreva um número, como 12 ou 12,5.', treineAntes: 'Rode os testes antes de verificar.', treineDeNovo: 'Você mudou alguma coisa: rode os testes de novo antes de verificar.',
    certeza: 'Antes de verificar: quanta certeza você tem?', certeza1: 'Chute', certeza2: 'Acho que sim', certeza3: 'Tenho certeza', certezaCurto: 'Certeza?', certeza1c: 'Chute', certeza2c: 'Acho', certeza3c: 'Certeza',
    calibrou: 'Você tinha certeza e acertou: confiança bem calibrada.', surpresa: 'Você tinha certeza e não era isso. Ótimo: é a surpresa que mais ensina.',
    casoNovo: 'Caso novo', casoNovoTx: 'Outro lugar, a mesma ideia. Tente sem ver o raciocínio.', regraDiario: 'Para o diário', ideia: 'A ideia', termos: 'Palavras do caso',
    fimTitulo: 'Missão concluída', fimXp: '+{n} XP', fimNivel: 'Domínio: {n}', nivel1: 'Reconhecer', nivel2: 'Aplicar', nivel3: 'Transferir',
    nivelExp1: 'Você usou o raciocínio pronto em alguma etapa. Volte depois e resolva sem ele para subir de domínio.', nivelExp2: 'Resolveu as etapas sozinho. Jogue de novo errando no máximo uma pergunta e acerte o caso novo sem ajuda para chegar a Transferir.', nivelExp3: 'Resolveu tudo e ainda levou a ideia para um caso novo.',
    proxima: 'Próxima missão', proximaCurto: 'Próxima', paraEstante: 'Voltar ao formigueiro', paraEstanteCurto: 'Formigueiro', retomando: 'Você parou aqui da última vez.',
    ordemCima: 'Subir', ordemBaixo: 'Descer', posicao: 'posição {a} de {b}',
    textoMaior: 'Texto maior', contraste: 'Mais contraste', animacoes: 'Animações', sons: 'Sons', metricas: 'Métricas anônimas', metricasTx: 'Ajudam a descobrir onde as pessoas travam. Nada que você digita sai do aparelho.',
    apagar: 'Apagar meu progresso neste aparelho', apagarQ: 'Tem certeza? Clique de novo para apagar.', apagado: 'Progresso apagado.', sim: 'Ligado', nao: 'Desligado', auto: 'Seguir o sistema',
    quemAda: 'Ada, guia da colônia', quemTico: 'Tico, aprendiz', quemRuth: 'Dona Ruth, mentora',
    rodape: 'Ant.api faz parte da Code Fauna, uma coleção gratuita e open source de jogos para aprender tecnologia. O jogo é gratuito, roda no navegador e tem a primeira missão sem conta.', privacidade: 'Privacidade', termosUso: 'Termos de uso', ementa: 'Ementa', codigo: 'Código no GitHub', jogoLink: 'Jogar', aulasLink: 'Aulas para ler', todosJogos: 'Todos os jogos da Code Fauna', gdd: 'Documento de design (GDD)', licenca: 'Código sob AGPL-3.0, conteúdo e arte sob CC BY-NC-SA 4.0.',
    erroCarregar: 'Não deu para abrir o jogo. Tente atualizar a página.', semArmazenamento: 'Este navegador não deixa guardar o progresso. Dá para jogar, mas ele some ao fechar.',
    nivelNome1: 'Ovo', nivelNome2: 'Larva', nivelNome3: 'Operária', nivelNome4: 'Cortadeira', nivelNome5: 'Jardineira de fungo', nivelNome6: 'Engenheira de túneis', nivelNome7: 'Guardiã da Atlas', nivelNome8: 'Arquiteta de câmaras', nivelNome9: 'Mensageira das colônias', nivelNome10: 'Rainha da Atlas',
  },
  en: {
    titulo: 'Free back-end and API course, as a game · Ant.api',
    voltarCf: 'Back to Code Fauna', ajustes: 'Settings', fechar: 'Close', idioma: 'Language', inicio: 'Home',
    lead: 'In the Atlas Colony, every chamber of the anthill is a service and every tunnel is a call. With Ada, you serve the requests from the neighbouring stations: read HTTP, write the contract, validate, store without duplicates, protect, queue, sign the notices and ship without breaking anyone who already depends on you.',
    comecar: 'Start the journey', continuar: 'Continue', continuarMissao: 'Continue: {m}', proximaMissao: 'Next mission:', primeiraVez: 'The first mission takes one minute.',
    xp: 'XP', nivel: 'Level', sequencia: 'Day streak', meta: 'Weekly goal', metaDias: '{a} of {b} days', semMeta: 'Set a goal',
    estante: 'The anthill', estanteTx: 'Each world is a chamber, in four layers of sand. Each chamber has three missions: two at the workbench and one workshop where you write the code. When you finish, the chamber fills with leaves.',
    ato: 'Act {n}', mundo: 'World {n}', missoesDe: '{a} of {b} missions', travado: 'Finish world {n} to open', aberto: 'Open', completo: 'Complete',
    gavetas: 'Colony shortcuts', revisao: 'Review', revisaoTx: '{n} cards for today', revisaoNada: 'Nothing for today', diario: 'Rule journal', diarioTx: '{n} rules written down',
    conquistas: 'Achievements', conquistasTx: '{a} of {b} seals', certificado: 'Certificate', certificadoTx: '{a} of {b} missions', jaSei: 'I know a bit', jaSeiTx: 'Quick test per act',
    projeto: 'Final project', projetoTx: 'The public API plan',
    sumario: 'Contents', vaiSaber: 'By the end of this world you can', desafioAto: 'Act challenge', nova: 'New', emAndamento: 'In progress', concluida: 'Completed', pulada: 'Unlocked by the test',
    jogar: 'Play', jogarDeNovo: 'Play again', retomar: 'Resume', voltarEstante: 'Back to the anthill',
    passo: 'Step {a} of {b}', verificar: 'Check', seguir: 'Continue', pedirDica: 'Get a hint', dicaN: 'Hint {a} of {b}', exemplo: 'See the reasoning', comecarMissao: 'Start the mission',
    certo: 'Right!|Got it!|Spot on!|Nailed it!', quase: 'Almost', ainda: 'Not yet', escolhaUma: 'Pick an option before checking.', escolhaAlgo: 'Mark at least one option.', classifiqueTodos: 'Pick a group for each item.', preenchaTudo: 'Fill in every cell.', digiteNumero: 'Type a number, such as 12 or 12.5.', treineAntes: 'Run the tests before checking.', treineDeNovo: 'You changed something: run the tests again before checking.',
    certeza: 'Before checking: how sure are you?', certeza1: 'Guess', certeza2: 'I think so', certeza3: 'I\'m sure', certezaCurto: 'How sure?', certeza1c: 'Guess', certeza2c: 'Think so', certeza3c: 'Sure',
    calibrou: 'You were sure and you were right: well-calibrated confidence.', surpresa: 'You were sure and it wasn\'t that. Great: this is the surprise that teaches most.',
    casoNovo: 'New case', casoNovoTx: 'Somewhere else, the same idea. Try without seeing the reasoning.', regraDiario: 'For the journal', ideia: 'The idea', termos: 'Words in this case',
    fimTitulo: 'Mission complete', fimXp: '+{n} XP', fimNivel: 'Mastery: {n}', nivel1: 'Recognise', nivel2: 'Apply', nivel3: 'Transfer',
    nivelExp1: 'You used the ready-made reasoning in some step. Come back later and solve it without it to level up.', nivelExp2: 'You solved the steps on your own. Play again with one wrong answer at most, and get the new case right without help to reach Transfer.', nivelExp3: 'You solved everything and carried the idea into a new case.',
    proxima: 'Next mission', proximaCurto: 'Next', paraEstante: 'Back to the anthill', paraEstanteCurto: 'Anthill', retomando: 'You stopped here last time.',
    ordemCima: 'Move up', ordemBaixo: 'Move down', posicao: 'position {a} of {b}',
    textoMaior: 'Larger text', contraste: 'More contrast', animacoes: 'Animations', sons: 'Sounds', metricas: 'Anonymous metrics', metricasTx: 'They help find where people get stuck. Nothing you type leaves your device.',
    apagar: 'Delete my progress on this device', apagarQ: 'Are you sure? Click again to delete.', apagado: 'Progress deleted.', sim: 'On', nao: 'Off', auto: 'Follow the system',
    quemAda: 'Ada, colony guide', quemTico: 'Tico, apprentice', quemRuth: 'Dona Ruth, mentor',
    rodape: 'Ant.api is part of Code Fauna, a free and open source collection of games to learn technology. The game is free, runs in the browser and the first mission needs no account.', privacidade: 'Privacy', termosUso: 'Terms of use', ementa: 'Syllabus', codigo: 'Code on GitHub', jogoLink: 'Play', aulasLink: 'Lessons to read', todosJogos: 'All Code Fauna games', gdd: 'Design document (GDD)', licenca: 'Code under AGPL-3.0, content and art under CC BY-NC-SA 4.0.',
    erroCarregar: 'Could not open the game. Try reloading the page.', semArmazenamento: 'This browser won\'t let us save progress. You can play, but it is lost when you close it.',
    nivelNome1: 'Egg', nivelNome2: 'Larva', nivelNome3: 'Worker', nivelNome4: 'Leafcutter', nivelNome5: 'Fungus gardener', nivelNome6: 'Tunnel engineer', nivelNome7: 'Atlas guardian', nivelNome8: 'Chamber architect', nivelNome9: 'Messenger of the colonies', nivelNome10: 'Queen of Atlas',
  },
};

export function t(chave, vars) {
  let s = T[lang][chave] ?? T.pt[chave] ?? chave;
  if (vars) for (const [k, v] of Object.entries(vars)) s = s.replaceAll(`{${k}}`, v);
  return s;
}
