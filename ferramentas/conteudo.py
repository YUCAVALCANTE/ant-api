"""Ant.api: peças para escrever o conteúdo das missões em Python (PT e EN lado a lado).
Os arquivos ato1.py … ato4.py usam estas funções; gerar_conteudo.py junta tudo em conteudo/jogo.json."""

def L(pt, en):
    return {"pt": pt, "en": en}

# ---------- contextos ----------
def recibos(*itens):
    return {"tipo": "recibos", "itens": [{"rot": r, "val": v} for r, v in itens]}
def tabela(colunas, linhas, legenda=None):
    return {"tipo": "tabela", "colunas": colunas, "linhas": linhas, **({"legenda": legenda} if legenda else {})}
def nota(texto, titulo=None):
    return {"tipo": "nota", "texto": texto, **({"titulo": titulo} if titulo else {})}
def ficha(titulo, *linhas):
    return {"tipo": "ficha", "titulo": titulo, "linhas": [list(x) for x in linhas]}
def troca(titulo, texto):
    """bloco de HTTP cru (pedido e resposta, log, cabeçalhos) em fonte mono; texto pode ser str ou L(...)"""
    return {"tipo": "troca", "titulo": titulo, "texto": texto}
def fluxo(colunas, legenda=None):
    """colunas = [[nó, nó], [nó], ...]; nó = L(...) ou (L(...), True) para destacar"""
    cols = [[{"t": n[0], "destaque": True} if isinstance(n, tuple) else {"t": n} for n in c] for c in colunas]
    return {"tipo": "fluxo", "colunas": cols, **({"legenda": legenda} if legenda else {})}

# ---------- exercícios ----------
def _base(tipo, enunciado, explica, pistas, contexto=None, **extra):
    assert len(pistas) == 2, enunciado
    d = {"tipo": tipo, "enunciado": enunciado, "explica": explica, "pistas": pistas}
    if contexto: d["contexto"] = contexto if isinstance(contexto, list) else [contexto]
    d.update({k: v for k, v in extra.items() if v is not None})
    return d

_giro = [0]

def _girar(opcoes):
    """Põe a certa numa posição que gira (A, B, C, A...), mantendo a ordem das erradas.
    Sem isso, quem escreve tende a pôr a certa sempre no começo."""
    certa = next(o for o in opcoes if o[1])
    erradas = [o for o in opcoes if not o[1]]
    alvo = _giro[0] % len(opcoes)
    _giro[0] += 1
    return erradas[:alvo] + [certa] + erradas[alvo:]

def escolha(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa, porque)]: exatamente uma certa; o porquê aparece quando a pessoa escolhe aquela ficha."""
    assert sum(1 for o in opcoes if o[1]) == 1, enunciado
    opcoes = _girar(opcoes)
    return _base("escolha", enunciado, explica, pistas, contexto, apoio=apoio,
                 opcoes=[{"texto": t, "certa": c, "porque": p} for t, c, p in opcoes])

def multipla(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa)]"""
    assert any(c for _, c in opcoes) and not all(c for _, c in opcoes), enunciado
    return _base("multipla", enunciado, explica, pistas, contexto, apoio=apoio, opcoes=[{"texto": t, "certa": c} for t, c in opcoes])

def classificar(enunciado, categorias, itens, explica, pistas, contexto=None, apoio=None):
    """categorias = [(id, nome)]; itens = [(texto, id)]"""
    ids = {c[0] for c in categorias}
    assert all(i[1] in ids for i in itens), enunciado
    return _base("classificar", enunciado, explica, pistas, contexto, apoio=apoio,
                 categorias=[{"id": i, "nome": n} for i, n in categorias], itens=[{"texto": t, "cat": c} for t, c in itens])

def ordenar(enunciado, itens, explica, pistas, contexto=None, apoio=None):
    """itens já na ordem certa; o jogo embaralha"""
    return _base("ordenar", enunciado, explica, pistas, contexto, apoio=apoio, itens=itens)

def _casa(cond, cfg):
    return all((cfg.get(k) in v) if isinstance(v, (list, tuple)) else cfg.get(k) == v for k, v in cond.items())

def resultado_bancada(testes, cfg):
    """devolve [(resposta, ok)] de cada teste para a configuração cfg (o JS faz a mesma conta)"""
    out = []
    for t in testes:
        for c in t["casos"]:
            if _casa(c["se"], cfg):
                out.append((c["resposta"], c["ok"])); break
    return out

def bancada(enunciado, campos, inicial, testes, solucao, explica, pistas, modo="servidor", apoio=None, contexto=None):
    """Bancada da Colônia Atlas: um servidor simulado por tabela de decisão.
    modo 'cliente': a pessoa monta o pedido (método, rota, cabeçalhos, corpo) e vê a resposta do servidor.
    modo 'servidor': a pessoa ajusta o servidor e roda uma bateria de pedidos de teste.
    campos  = [(id, L(rótulo), [(valor, L(rótulo do valor)), ...])]
    inicial = {id: valor}  (precisa reprovar em pelo menos um teste)
    testes  = [teste(L(nome), "pedido em texto", [caso(...), ..., caso({}, ...)])]  (o último caso é o padrão, sem condição)
    solucao = {id: valor}  (precisa passar em todos; o CI confere)"""
    ids = {c[0]: {v[0] for v in c[2]} for c in campos}
    assert modo in ("cliente", "servidor"), enunciado
    for cfg in (inicial, solucao):
        assert set(cfg) == set(ids) and all(cfg[k] in ids[k] for k in cfg), (enunciado, cfg)
    for t in testes:
        assert t["casos"] and t["casos"][-1]["se"] == {}, ("último caso precisa ser o padrão", t["nome"])
        for c in t["casos"]:
            for k, v in c["se"].items():
                vs = v if isinstance(v, (list, tuple)) else [v]
                assert k in ids and all(x in ids[k] for x in vs), (enunciado, k, v)
    assert all(ok for _, ok in resultado_bancada(testes, solucao)), ("a solução não passa", enunciado)
    assert not all(ok for _, ok in resultado_bancada(testes, inicial)), ("o inicial já passa", enunciado)
    return _base("bancada", enunciado, explica, pistas, contexto, apoio=apoio, modo=modo,
                 campos=[{"id": i, "rotulo": r, "valores": [{"v": v, "rotulo": rv} for v, rv in vals]} for i, r, vals in campos],
                 inicial=inicial, testes=testes, solucao=solucao)

def teste(nome, pedido, casos):
    return {"nome": nome, "pedido": pedido, "casos": casos}

def caso(se, resposta, ok):
    """se = {campo: valor ou [valores]}; resposta = texto (pode ser L(...)) do que o servidor devolve; ok = passou?"""
    return {"se": se, "resposta": resposta, "ok": ok}

def passo(pedido, espera, avancar=None, para=True):
    """pedido = {"metodo","rota","cabecalhos","corpo"}; espera = {"status", "cabecalhos": {nome: valor|True|False},
    "campos": {"a.b": valor}, "tem": [...], "naoTem": [...], "dados": {"caminho": valor}}; avancar = segundos no relógio antes do pedido"""
    d = {"pedido": pedido, "espera": espera}
    if avancar: d["avancar"] = avancar
    if not para: d["para"] = False
    return d

def oficina(enunciado, inicial, testes, solucao, explica, pistas, contexto=None, apoio=None, referencia=None):
    """Oficina: a pessoa ESCREVE JavaScript. O código define function tratar(pedido, ctx) e devolve {status, cabecalhos, corpo}.
    pedido = {metodo, caminho, consulta, cabecalhos (nomes em minúsculas), corpoCru, corpo (JSON já lido, null se vazio, undefined se inválido)}
    ctx = {dados (estado do teste, persiste entre os passos), agora() em ms, novoId(prefixo), hmacSha256Hex(segredo, texto),
           iguaisTempoConstante(a, b), log(...)}
    testes = [{"nome": L(...), "dados": {...} opcional, "passos": [passo(...), ...]}]
    O CI (testes/oficina.mjs) confere: a solução passa em tudo e o inicial não passa."""
    assert "function tratar" in inicial and "function tratar" in solucao, enunciado
    assert testes and all(t["passos"] for t in testes), enunciado
    return _base("oficina", enunciado, explica, pistas, contexto, apoio=apoio, inicial=inicial, testes=testes, solucao=solucao, referencia=referencia)

def numero(enunciado, resposta, explica, pistas, contexto=None, unidade=None, tolerancia=0.05, rotulo=None, dica_erro=None, apoio=None):
    return _base("numero", enunciado, explica, pistas, contexto, apoio=apoio, resposta=resposta, unidade=unidade, tolerancia=tolerancia,
                 rotulo=rotulo, dicaErro=dica_erro)

def termo(t, d):
    return {"t": t, "d": d}

def missao(id, mundo, titulo, quem, abertura, ideia, termos, etapas, transf, regra, revisao, resumo=None, desafio=False, oficina=False):
    assert quem in ("ada", "tico", "ruth")
    assert all(r["tipo"] == "escolha" for r in revisao) and revisao, id
    d = {"id": id, "mundo": mundo, "titulo": titulo, "quem": quem, "abertura": abertura, "ideia": ideia, "termos": termos,
         "etapas": etapas, "transf": transf, "regra": regra, "revisao": revisao}
    if resumo: d["resumo"] = resumo
    if desafio: d["desafio"] = True
    if oficina: d["oficina"] = True
    return d

# ---------- mundos e atos (a ordem e os atos vêm do GDD e de conteudo/site.json) ----------
ATOS = [
    {"nome": L("Reconhecer", "Recognise")},
    {"nome": L("Construir", "Build")},
    {"nome": L("Diagnosticar", "Diagnose")},
    {"nome": L("Integrar", "Integrate")},
]
# nome em português (o mesmo da ementa, conteudo/site.json nome_pt) e em inglês
MUNDOS = [
    (1, L("Pedidos", "Requests"), "seta", L("Cliente, servidor, HTTP, métodos e status", "Client, server, HTTP, methods and status codes")),
    (2, L("Contratos", "Contracts"), "contrato", L("Recursos, REST, JSON e contratos", "Resources, REST, JSON and contracts")),
    (3, L("Validação", "Validation"), "peneira", L("Esquemas, erros, paginação e filtros", "Schemas, errors, pagination and filters")),
    (4, L("Armazém", "Storage"), "pote", L("Persistência, transações e idempotência", "Persistence, transactions and idempotency")),
    (5, L("Identidade", "Identity"), "chave", L("Autenticação, autorização e escopos", "Authentication, authorisation and scopes")),
    (6, L("Arquitetura", "Architecture"), "camadas", L("Camadas, domínio e dependências", "Layers, domain and dependencies")),
    (7, L("Desempenho", "Performance"), "relogio", L("Cache, limites e invalidação", "Caching, limits and invalidation")),
    (8, L("Filas", "Async"), "fila", L("Filas, jobs, novas tentativas e dead letter", "Queues, jobs, retries and dead letters")),
    (9, L("Eventos", "Events"), "sino", L("Webhooks, assinatura e deduplicação", "Webhooks, signatures and deduplication")),
    (10, L("Alternativas", "Alternatives"), "grafo", L("GraphQL, contratos e trade-offs", "GraphQL, contracts and trade-offs")),
    (11, L("Resiliência", "Resilience"), "lupa", L("Timeouts, observabilidade e testes", "Timeouts, observability and testing")),
    (12, L("Publicação", "Delivery"), "pacote", L("Documentação, versionamento e integração", "Documentation, versioning and integration")),
]
