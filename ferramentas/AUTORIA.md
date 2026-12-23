# Como escrever o conteúdo do Ant.api

Ant.api ensina back-end e APIs (contratos, regras de negócio e serviços no servidor). Público: iniciantes com noções de programação, mas o curso vai até o **nível profissional**. O dono do projeto pediu expressamente: **nada superficial**, nada de "só ensina o básico". Casos reais, prática de verdade, decisões com consequência, dificuldade crescente.

## Universo
- Colônia Atlas: um formigueiro de saúvas que é um sistema de serviços. Câmaras = partes do sistema: portão (gateway/API), dados (jardim de fungo = banco), fila, tarefas (workers), fila morta (dead letter), estoque, ninho da Ada.
- Pedidos chegam como pedaços de folha. Outras colônias e estações são clientes e parceiros.
- **Ada** (`quem="ada"`): saúva, guia. Explica e orienta, nunca resolve pela pessoa.
- **Tico** (`quem="tico"`): joaninha-vermelha, aprendiz. Traz hipóteses incompletas ou erradas que a pessoa precisa corrigir.
- **Dona Ruth** (`quem="ruth"`): tatuzinho-de-jardim, mentora de campo, veterana de incidentes. Questiona resultados, traz o caso de produção.
- Nomes de mundos ficam em inglês nos dados (Requests, Contracts…); na tela aparecem em português.

## Formato (Python, PT e EN lado a lado)
Arquivos `ferramentas/atoN.py` com `from conteudo import *` e uma lista `M` de `missao(...)`. **Exatamente 2 missões por mundo**, ids `mNNa` e `mNNb`. Leia `ferramentas/conteudo.py` (helpers) e, como modelo de estilo e densidade, `/home/user/axolotl-dl/ferramentas/ato1.py` (só leitura; é outro curso).

`missao(id, mundo, titulo, quem, abertura, ideia, termos, etapas, transf, regra, revisao, resumo=...)`
- `abertura`: a situação na colônia (caso concreto, com números, nomes de rota, horários).
- `ideia`: o conceito explicado com precisão técnica (pode usar **negrito**). 3 a 6 frases. Sem enrolação.
- `termos`: 2 a 4 `termo(L(...), L(...))`.
- `etapas`: **5 a 7 exercícios** em dificuldade crescente; o último ou penúltimo é difícil (caso de produção, armadilha real).
- `transf`: 1 exercício de transferência (situação nova, menos apoio).
- `regra`: a regra de bolso, 1 frase.
- `revisao`: 1 a 2 `escolha` curtas para a revisão espaçada.
- `resumo`: o problema da missão em 1 frase.

Tipos de exercício (todos com `explica` e exatamente 2 `pistas` em níveis: pergunta orientadora, depois exemplo parcial):
- `escolha` (3 opções; uma certa; cada opção com o porquê). As erradas devem ser **erros que profissionais cometem de verdade**, plausíveis e do mesmo tamanho da certa. A certa **não** pode ser sempre a mais longa (o CI mede).
- `multipla`, `classificar`, `ordenar`, `numero` (contas reais: tempo de backoff, tamanho de página, TTL, limite de taxa...).
- **`bancada`** (o laboratório do jogo, obrigatório: **pelo menos 1 por missão**, e de preferência a etapa mais difícil): um servidor simulado por tabela de decisão.
  - `modo="servidor"`: a pessoa ajusta campos de configuração do servidor (selects) e roda uma bateria de pedidos de teste. `inicial` reprova; `solucao` aprova (as funções conferem com assert).
  - `modo="cliente"`: a pessoa monta o pedido (campos: método, rota, cabeçalho, corpo...) e cada "teste" mostra o que o servidor devolve; normalmente 1 teste com a meta.
  - Cada `teste(L(nome), "pedido em texto HTTP", [caso({campo: valor ou [valores]}, resposta, ok), ..., caso({}, resposta_padrao, ok)])`. Primeiro caso que casa vence; o último é o padrão sem condição. A `resposta` é o que a pessoa vê (status, cabeçalhos, corpo resumido; pode ser L(...) se tiver texto em língua natural). Faça as respostas erradas serem **realistas e instrutivas** (ex.: o pedido duplicado #4513 aparecendo, um 500 com stack trace curto, um 401 vs 403).
  - Os campos devem ter de 2 a 4 valores cada, 2 a 4 campos, com combinações erradas que façam sentido. A solução deve exigir pensar (não pode ser "ligar tudo"). Se "ligar tudo" passar, inclua um teste que reprove o exagero (ex.: cache longo demais servindo dado velho, timeout alto demais esgotando conexões).
- Contexto opcional por exercício: `troca(L(título), "texto HTTP/log em mono")`, `tabela`, `nota`, `ficha`, `fluxo`.

Exemplo de bancada (mundo 4):
```python
bancada(L("Ajuste o portão para que a repetição não crie um segundo pedido.", "Set up the gate so the retry doesn't create a second order."),
  [("chave", L("Idempotency-Key", "Idempotency-Key"), [("ignorar", L("ignorar", "ignore")), ("guardar", L("guardar chave e resposta por 24 h", "store key and response for 24 h"))]),
   ("corpo", L("Mesma chave, corpo diferente", "Same key, different body"), [("devolver", L("devolver a resposta guardada", "return the stored response")), ("422", L("recusar com 422", "reject with 422"))])],
  {"chave": "ignorar", "corpo": "devolver"},
  [teste(L("Repetição igual", "Identical retry"), "POST /pedidos\nIdempotency-Key: folha-77\n{\"item\":\"semente\",\"qtd\":12}",
     [caso({"chave": "guardar"}, "201 Created · pedido #4512 (resposta guardada)", True), caso({}, "201 Created · pedido #4513  ← duplicado", False)]),
   teste(L("Mesma chave, outro corpo", "Same key, other body"), "POST /pedidos\nIdempotency-Key: folha-77\n{\"item\":\"semente\",\"qtd\":40}",
     [caso({"chave": "guardar", "corpo": "422"}, "422 Unprocessable Content · chave já usada com outro corpo", True),
      caso({"chave": "guardar"}, "201 Created · pedido #4512 (12 sementes, e o cliente acha que pediu 40)", False),
      caso({}, "201 Created · pedido #4513", False)])],
  {"chave": "guardar", "corpo": "422"},
  L("...", "..."), [L("...", "..."), L("...", "...")])
```

## Profundidade esperada (checklist por mundo)
Use fatos corretos e atuais (RFC 9110 semântica HTTP, RFC 9457 problem details, OWASP API Top 10 2023, OAuth 2.x/2.1, RFC 6585 429, RFC 9111 cache, HTTP 425/409/412/428 etc.). Não invente cabeçalhos. Casos reais: Stripe Idempotency-Key, GitHub API paginação por Link, webhooks assinados com HMAC + timestamp (Stripe/GitHub), Retry-After, ETag/If-None-Match/If-Match, cursores opacos.
- Fronteiras: **SQL é de outro curso (Mole.sql)**: fale de transação, isolamento, consistência e persistência em nível de API, sem ensinar sintaxe SQL. **Arquitetura de software ampla é de outro curso (Heron.arch)**: o mundo 6 fica no nível da API (handler/controller, serviço de domínio, repositório, injeção de dependência, onde mora a validação, regra de negócio fora do HTTP).
- Texto em português do Brasil, claro, frases curtas, sem travessões longos (—) no meio das frases; inglês britânico natural (não tradução literal).
- Nada de pegadinha boba nem de definição decorada: cada exercício é uma decisão num caso.
- Números e respostas têm que estar certos. Confira cada conta.

## Entrega
Rode `python3 ferramentas/gerar_conteudo.py` só depois de todos os atos existirem; para conferir o seu arquivo sozinho: `cd ferramentas && python3 -c "import atoN; print(len(atoN.M))"` (as asserções da bancada rodam na importação).

## Oficina (a pessoa ESCREVE código)
Além da bancada (ajustar opções), cada mundo tem uma terceira missão `mNNc` com `oficina=True` em que a pessoa **escreve JavaScript** e o jogo confere pelo comportamento. Helper `oficina(enunciado, inicial, testes, solucao, explica, pistas, contexto=None, referencia=None)` em `conteudo.py` (leia a docstring) e `passo(pedido, espera, avancar=None)`.
- O código define `function tratar(pedido, ctx)` e devolve `{status, cabecalhos, corpo}` (síncrono). `pedido`: `metodo`, `caminho`, `consulta` (query já lida), `cabecalhos` (nomes em minúsculas), `corpoCru` (texto exato), `corpo` (JSON lido; `null` se vazio; `undefined` se inválido). `ctx`: `dados` (estado do teste, persiste entre passos; pode vir pré-carregado em `"dados"` do teste), `agora()` em ms (relógio do teste; `avancar` em segundos no passo), `novoId(prefixo)` (gera `prefixo_1`, `prefixo_2`...), `hmacSha256Hex(segredo, texto)`, `iguaisTempoConstante(a, b)`, `log(...)`.
- `espera`: `status`; `cabecalhos` {nome: valor exato | True (precisa existir) | False (não pode existir)}; `campos` {"caminho.no.corpo": valor}; `tem`/`naoTem` [caminhos]; `dados` {"caminho em ctx.dados": valor} (para conferir o estado, ex.: que só existe 1 pedido).
- `inicial`: um esqueleto realista com TODOs ou com o bug do caso (precisa reprovar). `solucao`: código limpo e idiomático (precisa passar). Os testes devem pegar as soluções erradas comuns (ex.: comparar assinatura do JSON re-serializado em vez do `corpoCru`; aceitar chave igual com corpo diferente). 3 a 6 testes por oficina, com nomes que digam o que está sendo provado.
- Código de nível de iniciante no começo (montar uma resposta, ler um cabeçalho) e de nível profissional no fim (idempotência com conflito, verificação de webhook com tolerância de tempo e dedup, paginação por cursor, autorização por objeto, token bucket, circuit breaker simples).
- A missão `mNNc` tem 3 a 5 etapas, das quais **pelo menos 2 são oficinas** (as outras podem ser escolha/numero para ler um resultado), e a `transf` também é uma oficina num caso novo. Não repita o que as missões a e b já pedem como opção de bancada: aqui a pessoa implementa.
- Conferir: `cd ferramentas && python3 -c "import json, atoN; print(json.dumps(atoN.M))" > /tmp/atoN.json && node ../testes/oficina.mjs /tmp/atoN.json` (deve dizer 0 problemas).
