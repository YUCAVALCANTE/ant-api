"""Ato 4 · Integrar: mundos 10 (Alternatives), 11 (Resilience) e 12 (Delivery)."""
from conteudo import *

M = []

# ======================= Mundo 10 · Alternatives =======================
M.append(missao("m10a", 10, L("A tela que pedia o jardim inteiro", "The screen that asked for the whole garden"), "ada",
  L("A estação Brejo lançou um app que mostra, numa tela só, os últimos 20 pedidos com o cliente e os itens de cada um. Pelo REST, o app fazia 1 chamada a `GET /pedidos`, mais 20 a `GET /clientes/{id}`, e recebia 40 campos por pedido para usar 6. A equipe pôs um GraphQL na frente. Na primeira semana, cada abertura da tela gerou 141 consultas ao jardim de fungo, e às 19h40 de quinta alguém mandou uma consulta com 30 níveis aninhados que travou o portão.",
    "Brejo station launched an app that shows, on a single screen, the last 20 orders with each one's customer and items. Over REST, the app made 1 call to `GET /pedidos`, plus 20 to `GET /clientes/{id}`, and got 40 fields per order to use 6. The team put GraphQL in front. In the first week, every time the screen opened it fired 141 queries at the fungus garden, and at 19:40 on Thursday someone sent a query nested 30 levels deep that froze the gate."),
  L("Em REST, o recurso define a forma da resposta: o cliente recebe **dados em excesso** (campos que não usa) ou **em falta** (precisa de mais chamadas). Em GraphQL, o cliente descreve a forma, e cada campo é preenchido por um **resolver**. Um resolver ingênuo que busca um item de cada vez causa o **problema N+1**: uma consulta para a lista e mais uma para cada item. O **DataLoader** junta as chaves pedidas no mesmo ciclo e faz uma busca em lote, com cache que vale só para aquela requisição. Como quem escolhe a consulta é o cliente, o servidor precisa de **limite de profundidade e de custo**, de autorização **por campo**, e de aceitar dois custos: o cache HTTP fica mais difícil (tudo é POST num endpoint só) e erros costumam vir com status 200 dentro do campo `errors`. **Aliases** e lotes deixam um único POST pedir o mesmo campo mil vezes, o que fura o limite de taxa por requisição: o custo precisa contar cada alias. E a introspecção fica desligada em produção para quem é de fora.",
    "In REST, the resource defines the response's shape: the client gets **over-fetching** (fields it doesn't use) or **under-fetching** (it needs more calls). In GraphQL, the client describes the shape, and each field is filled in by a **resolver**. A naive resolver that fetches one item at a time causes the **N+1 problem**: one query for the list and one more for every item. **DataLoader** gathers the keys requested in the same tick and does one batched fetch, with a cache that lasts only for that request. Because the client chooses the query, the server needs **depth and cost limits**, **per-field** authorisation, and has to accept two costs: HTTP caching gets harder (everything is a POST to a single endpoint) and errors usually arrive with status 200 inside the `errors` field. **Aliases** and batching let a single POST ask for the same field a thousand times, which slips past a per-request rate limit: the cost has to count every alias. And introspection stays off in production for outsiders."),
  [termo(L("Resolver", "Resolver"), L("A função que busca o valor de um campo do esquema GraphQL.", "The function that fetches the value of one field in the GraphQL schema.")),
   termo(L("Problema N+1", "N+1 problem"), L("Uma consulta para a lista e mais uma para cada item dela.", "One query for the list plus one more for each of its items.")),
   termo(L("DataLoader", "DataLoader"), L("Junta as chaves pedidas no mesmo ciclo e faz uma busca em lote, com cache por requisição.", "Gathers the keys requested in the same tick and does one batched fetch, with a per-request cache.")),
   termo(L("Custo de consulta", "Query cost"), L("Estimativa de quantos nós uma consulta vai resolver, calculada antes de executar.", "An estimate of how many nodes a query will resolve, worked out before running it."))],
  [escolha(L("No REST antigo, cada tela fazia 21 chamadas e baixava 40 campos por pedido para usar 6. O que ataca a causa?", "On the old REST API, each screen made 21 calls and downloaded 40 fields per order to use 6. What tackles the cause?"),
     [(L("Deixar o cliente pedir campos e relações numa chamada", "Let the client ask for fields and relations in one call"), True, L("Isso: resolve a falta (uma chamada) e o excesso (só os 6 campos). Dá para fazer com GraphQL ou com `?fields=` e `?include=` no REST.", "Yes: it fixes under-fetching (one call) and over-fetching (only the 6 fields). You can do it with GraphQL or with `?fields=` and `?include=` in REST.")),
      (L("Guardar cada GET /clientes/{id} em cache no app por 60 s", "Cache every GET /clientes/{id} in the app for 60 seconds"), False, L("Ajuda na segunda abertura, mas a primeira continua com 21 idas e voltas e os 34 campos inúteis.", "It helps on the second open, but the first one still makes 21 round trips and carries the 34 useless fields.")),
      (L("Disparar as 21 chamadas em paralelo sobre HTTP/2", "Fire the 21 calls in parallel over HTTP/2"), False, L("Corta o tempo de espera, mas o servidor continua recebendo 21 pedidos e o app continua baixando campos que não usa.", "It cuts the waiting time, but the server still gets 21 requests and the app still downloads fields it doesn't use."))],
     L("Excesso e falta de dados vêm do mesmo lugar: o servidor decide a forma sem saber o que a tela precisa. Dar ao cliente o poder de descrever a forma resolve os dois, com GraphQL ou com campos e inclusões no REST.", "Over- and under-fetching come from the same place: the server decides the shape without knowing what the screen needs. Letting the client describe the shape fixes both, with GraphQL or with fields and includes in REST."),
     [L("Quais são os dois problemas: quantidade de chamadas e quantidade de campos?", "What are the two problems: number of calls and number of fields?"), L("A resposta certa reduz as chamadas para 1 e os campos para 6.", "The right answer brings calls down to 1 and fields down to 6.")]),
   numero(L("Cada pedido tem 5 itens. Os resolvers buscam um registro de cada vez: a lista de pedidos é 1 consulta, e cliente, itens de um pedido e produto de um item são 1 consulta cada. Quantas consultas ao jardim por abertura da tela?", "Each order has 5 items. The resolvers fetch one record at a time: the order list is 1 query, and the customer, one order's items and one item's product are 1 query each. How many queries hit the garden each time the screen opens?"),
     141, L("1 (pedidos) + 20 (um cliente por pedido) + 20 (itens de cada pedido) + 100 (um produto por item, 20 × 5) = **141**. É o N+1 empilhado em dois níveis.", "1 (orders) + 20 (one customer per order) + 20 (each order's items) + 100 (one product per item, 20 × 5) = **141**. It's N+1 stacked on two levels."),
     [L("Conte nível por nível: quantas vezes cada resolver roda?", "Count level by level: how many times does each resolver run?"), L("O resolver de produto roda uma vez por item: 20 pedidos × 5 itens.", "The product resolver runs once per item: 20 orders × 5 items.")],
     contexto=troca(L("Consulta da tela", "The screen's query"), "query Tela {\n  pedidos(ultimos: 20) {\n    id\n    cliente { nome }\n    itens {\n      qtd\n      produto { nome }\n    }\n  }\n}"),
     tolerancia=0.5, dica_erro=L("Não esqueça o nível mais fundo: um produto para cada um dos 100 itens.", "Don't forget the deepest level: one product for each of the 100 items.")),
   numero(L("Agora cliente, itens e produto usam DataLoader: cada nível junta as chaves e faz uma busca em lote. Quantas consultas por abertura da tela?", "Now customer, items and product use DataLoader: each level gathers its keys and does one batched fetch. How many queries per screen open?"),
     4, L("Uma por nível: pedidos, clientes dos 20 pedidos, itens dos 20 pedidos, produtos dos 100 itens. **4** consultas, em vez de 141. O número de consultas passa a depender da **profundidade** da consulta, não do tamanho da lista.", "One per level: orders, the 20 orders' customers, the 20 orders' items, the 100 items' products. **4** queries instead of 141. The query count now depends on the query's **depth**, not on the list's size."),
     [L("O DataLoader faz uma busca por nível, não por item.", "DataLoader does one fetch per level, not per item."), L("Conte os níveis: pedidos, cliente, itens, produto.", "Count the levels: orders, customer, items, product.")],
     tolerancia=0.1, dica_erro=L("O nível dos pedidos também conta como uma consulta.", "The orders level also counts as one query.")),
   escolha(L("O Tico quer criar o DataLoader de clientes uma única vez, global, quando o servidor sobe, “para aproveitar o cache entre todos os pedidos”. O que acontece?", "Tico wants to create the customer DataLoader once, globally, when the server starts, “to reuse the cache across every request”. What happens?"),
     [(L("Fica mais rápido e sem efeito colateral nenhum", "It gets faster with no side effects at all"), False, L("O cache dele não expira e não sabe quem está perguntando: o efeito colateral é grave.", "Its cache never expires and doesn't know who's asking: the side effect is serious.")),
      (L("Vaza dados entre usuários e serve dado velho", "Leaks data across users and serves stale data"), True, L("Isso: o cache do DataLoader guarda o resultado já autorizado para quem pediu primeiro, e nunca vê as atualizações. Ele deve nascer e morrer com cada requisição.", "Right: the DataLoader cache keeps the result as authorised for whoever asked first, and never sees updates. It should be born and die with each request.")),
      (L("Quebra o lote, que volta a buscar um por um", "It breaks batching, which goes back to one by one"), False, L("O lote continua funcionando; o problema é o cache compartilhado.", "Batching still works; the problem is the shared cache."))],
     L("O DataLoader foi feito para viver **uma requisição**: junta as chaves daquele pedido e evita buscar o mesmo cliente duas vezes nele. Global, ele vira um cache sem expiração e sem contexto de autorização. Cache entre requisições é outra camada, com TTL e chave que considera quem pergunta.", "DataLoader was built to live for **one request**: it gathers that request's keys and avoids fetching the same customer twice within it. Made global, it becomes a cache with no expiry and no authorisation context. Caching across requests is a separate layer, with a TTL and a key that accounts for who is asking."),
     [L("O resultado guardado depende de quem perguntou?", "Does the stored result depend on who asked?"), L("Pense no cliente que mudou o nome há 10 minutos e no usuário que não podia ver o e-mail.", "Think of the customer who changed their name 10 minutes ago and the user who couldn't see the email.")]),
   numero(L("O servidor estima o custo antes de executar: cada objeto que pode voltar conta 1. Qual é o custo desta consulta (e ela passa no limite de 1.000)?", "The server estimates cost before executing: each object that may come back counts 1. What is this query's cost (and does it pass the 1,000 limit)?"),
     2050, L("50 pedidos + 50 × 20 = 1.000 itens + 1.000 produtos (um por item) = **2.050**. Passa do limite de 1.000 e é recusada antes de tocar no jardim. Por isso o custo usa os argumentos `primeiros:`: listas sem limite máximo tornam a conta impossível.", "50 orders + 50 × 20 = 1,000 items + 1,000 products (one per item) = **2,050**. It's over the 1,000 limit and is rejected before touching the garden. That's why the cost uses the `primeiros:` arguments: lists with no maximum make the calculation impossible."),
     [L("Multiplique pelos tamanhos máximos pedidos em cada lista.", "Multiply by the maximum sizes requested in each list."), L("Itens: 50 × 20. Produtos: um para cada item.", "Items: 50 × 20. Products: one for each item.")],
     contexto=troca(L("Consulta recebida", "Incoming query"), "query {\n  pedidos(primeiros: 50) {\n    itens(primeiros: 20) {\n      produto { nome preco }\n    }\n  }\n}"),
     tolerancia=0.5, dica_erro=L("Some os três níveis: pedidos, itens e produtos.", "Add up the three levels: orders, items and products.")),
   escolha(L("O painel de erros da estação só conta respostas 5xx e mostra 0% há uma semana. A Brejo diz que a tela de pagamento aparece em branco. Qual é a correção?", "The station's error dashboard only counts 5xx responses and has shown 0% for a week. Brejo says the payment screen shows up blank. What's the fix?"),
     [(L("Passar a devolver 500 sempre que vier `errors`", "Start returning 500 whenever `errors` is present"), False, L("Mata a resposta parcial, que é um recurso do GraphQL: o resto da tela tinha dados válidos.", "It kills the partial response, which is a GraphQL feature: the rest of the screen had valid data.")),
      (L("Medir o campo `errors` por código e caminho", "Measure the `errors` field by code and path"), True, L("Isso: o erro estava na resposta o tempo todo. A métrica precisa ler `errors[].extensions.code` e `path`, não só o status.", "Yes: the error was in the response all along. The metric has to read `errors[].extensions.code` and `path`, not just the status.")),
      (L("Nada a fazer: com 200, o app recebeu o que pediu", "Nothing to do: with a 200, the app got what it asked for"), False, L("Recebeu `pagamento: null` e um erro. O status 200 só diz que o HTTP funcionou.", "It got `pagamento: null` and an error. The 200 only says HTTP worked."))],
     L("Em GraphQL sobre HTTP com `application/json`, um erro num campo costuma vir com **200**, o campo em `null` e uma entrada em `errors` com o `path`. Monitoria que só olha o status fica cega. Conte erros pelo código e pelo campo que falhou. Com `application/graphql-response+json`, erros de pedido (sintaxe, validação) usam 4xx; erros de campo continuam 200 parcial.", "In GraphQL over HTTP with `application/json`, an error in a field usually comes with **200**, the field set to `null`, and an entry in `errors` with the `path`. Monitoring that only looks at the status is blind. Count errors by code and by the field that failed. With `application/graphql-response+json`, request errors (syntax, validation) use 4xx; field errors stay as a partial 200."),
     [L("Onde o erro aparece numa resposta GraphQL?", "Where does the error show up in a GraphQL response?"), L("Olhe a lista `errors` e o `path` de cada erro.", "Look at the `errors` list and each error's `path`.")],
     contexto=troca(L("Resposta da tela de pagamento", "Payment screen response"), 'HTTP/1.1 200 OK\nContent-Type: application/json\n\n{"data": {"pedido": {"id": "4512", "pagamento": null}},\n "errors": [{"message": "tempo esgotado no serviço de pagamentos",\n             "path": ["pedido", "pagamento"],\n             "extensions": {"code": "UPSTREAM_TIMEOUT"}}]}')),
   bancada(L("Configure o GraphQL da estação Brejo para que a tela funcione rápido, as consultas abusivas sejam barradas e ninguém leia o e-mail de outra colônia.", "Configure Brejo station's GraphQL so the screen works fast, abusive queries are stopped and nobody reads another colony's email."),
     [("carregador", L("Resolvers de cliente e produto", "Customer and product resolvers"), [("item", L("uma busca por item", "one fetch per item")), ("lote", L("DataLoader por requisição", "per-request DataLoader"))]),
      ("profundidade", L("Limite de profundidade", "Depth limit"), [("sem", L("sem limite", "no limit")), ("4", L("máximo 4 níveis", "at most 4 levels")), ("10", L("máximo 10 níveis", "at most 10 levels"))]),
      ("autz", L("Autorização", "Authorisation"), [("rota", L("só no POST /graphql (token válido)", "only on POST /graphql (valid token)")), ("campo", L("por campo, dentro do resolver", "per field, inside the resolver"))]),
      ("abuso", L("Limite contra abuso", "Abuse limit"), [("taxa", L("100 POST /graphql por minuto por token", "100 POST /graphql per minute per token")), ("custo", L("custo máximo de 1.000 por consulta, contando cada alias", "maximum cost of 1,000 per query, counting every alias"))])],
     {"carregador": "item", "profundidade": "sem", "autz": "rota", "abuso": "taxa"},
     [teste(L("Tela de pedidos do app (6 níveis)", "App orders screen (6 levels)"), "POST /graphql\nAuthorization: Bearer <token da Brejo>\n\nquery Tela { pedidos(ultimos: 20) { itens { produto { fornecedor { colonia { nome } } } } } }",
        [caso({"profundidade": "4"}, '200 OK\n{"data": null, "errors": [{"message": "profundidade 6 excede o limite 4"}]}\n← a tela principal do app quebrou', False),
         caso({"carregador": "item"}, "200 OK · dados certos\n321 consultas ao jardim · 3,6 s por abertura", False),
         caso({}, "200 OK · dados certos\n5 consultas ao jardim · 180 ms", True)]),
      teste(L("Consulta abusiva (30 níveis)", "Abusive query (30 levels)"), "POST /graphql\n\nquery { pedidos { cliente { pedidos { cliente { pedidos { cliente { ... 30 níveis ... } } } } } } }",
        [caso({"profundidade": "sem", "abuso": "taxa"}, "(sem resposta)\n38 s de CPU, jardim a 100%, 504 no portão para todos os clientes", False),
         caso({"profundidade": "sem"}, L('200 OK\n{"errors": [{"message": "custo estimado excede 1.000"}]}\nbarrada pelo custo (listas sem primeiros: contam o máximo de 100); nada foi executado', '200 OK\n{"errors": [{"message": "custo estimado excede 1.000"}]}\nstopped by cost (lists without primeiros: count the maximum of 100); nothing was executed'), True),
         caso({}, '200 OK\n{"errors": [{"message": "profundidade 30 excede o limite"}]}\nnada foi executado', True)]),
      teste(L("E-mail de cliente de outra colônia", "Email of another colony's customer"), "POST /graphql\nAuthorization: Bearer <token da Brejo>\n\nquery { cliente(id: 88) { nome email } }   # 88 é da Colônia Boreal",
        [caso({"autz": "campo"}, '200 OK\n{"data": {"cliente": {"nome": "Boreal", "email": null}},\n "errors": [{"path": ["cliente", "email"], "extensions": {"code": "FORBIDDEN"}}]}', True),
         caso({}, '200 OK\n{"data": {"cliente": {"nome": "Boreal", "email": "compras@boreal.col"}}}\n← dado de outra colônia (OWASP API3:2023)', False)]),
      teste(L("1.000 aliases de cupom num só POST", "1,000 cupom aliases in a single POST"), "POST /graphql\nAuthorization: Bearer <token da Brejo>\n\nquery { c1: cupom(codigo: \"AAAA\") { desconto produto { nome } }\n        c2: cupom(codigo: \"AAAB\") { desconto produto { nome } }\n        ... c1000 }",
        [caso({"abuso": "custo"}, L('200 OK\n{"errors": [{"message": "custo 2.000 excede o limite de 1.000"}]}\nnada foi executado', '200 OK\n{"errors": [{"message": "custo 2.000 excede o limite de 1.000"}]}\nnothing was executed'), True),
         caso({}, L('200 OK  (1 POST: bem dentro do limite de 100 por minuto)\n{"data": {..., "c417": {"desconto": 50, ...}, ...}}\n← 1.000 códigos testados num pedido só; cupom de 50% descoberto', '200 OK  (1 POST: well within the 100-per-minute limit)\n{"data": {..., "c417": {"desconto": 50, ...}, ...}}\n← 1,000 codes tried in one request; 50% coupon discovered'), False)])],
     {"carregador": "lote", "profundidade": "10", "autz": "campo", "abuso": "custo"},
     L("O DataLoader tira o N+1 (uma consulta por nível). O limite de profundidade barra a consulta de 30 níveis, mas 4 é apertado demais: a tela legítima tem 6, e limite que quebra o próprio app é configuração errada. Token válido na rota não diz que esse token pode ler **este campo deste objeto**: a autorização mora no resolver (OWASP API3:2023, autorização por propriedade). E limite por requisição não vê aliases: um POST com 1.000 tentativas de cupom conta como 1. O limite que funciona mede o **custo**, alias por alias (e também barraria a consulta de 30 níveis; a profundidade é a barreira barata que vem antes).", "DataLoader removes the N+1 (one query per level). The depth limit stops the 30-level query, but 4 is too tight: the legitimate screen has 6, and a limit that breaks your own app is a misconfiguration. A valid token on the route doesn't say that token may read **this field of this object**: authorisation lives in the resolver (OWASP API3:2023, property-level authorisation). And a per-request limit can't see aliases: one POST with 1,000 coupon guesses counts as 1. The limit that works measures **cost**, alias by alias (it would also stop the 30-level query; depth is the cheap barrier that comes first)."),
     [L("Rode a bateria e leia cada resposta: qual teste cada campo derruba?", "Run the battery and read each response: which test does each field break?"), L("Lote para os resolvers, autorização no campo, um limite de profundidade que caiba na tela de 6 níveis e um limite que conte aliases.", "Batching for the resolvers, authorisation on the field, a depth limit that fits the 6-level screen and a limit that counts aliases.")])],
  escolha(L("A estação quer que a CDN guarde o catálogo público, que hoje é consultado por GraphQL em `POST /graphql`. O que funciona?", "The station wants the CDN to cache the public catalogue, which today is queried through GraphQL at `POST /graphql`. What works?"),
     [(L("Ligar o cache da CDN para POST /graphql pela URL", "Turn on CDN caching for POST /graphql by URL"), False, L("Toda consulta tem a mesma URL: a CDN serviria a resposta de uma consulta para outra.", "Every query has the same URL: the CDN would serve one query's response for another.")),
      (L("Consultas persistidas por GET, com Cache-Control", "Persisted queries over GET, with Cache-Control"), True, L("Isso: cada consulta registrada vira uma URL estável, `GET /graphql?id=<hash>&variables=...`, que a CDN sabe guardar.", "Yes: each registered query becomes a stable URL, `GET /graphql?id=<hash>&variables=...`, which the CDN knows how to cache.")),
      (L("Desistir da CDN e cachear só no app de cada cliente", "Give up on the CDN and cache only in each client's app"), False, L("Cada cliente ainda bate no servidor na primeira vez; perde o ganho da CDN para todo mundo.", "Every client still hits the server the first time; you lose the CDN's gain for everyone."))],
     L("O cache HTTP precisa de uma chave estável: método GET e URL. **Consultas persistidas** dão isso ao GraphQL: o cliente manda o hash de uma consulta já registrada, e a resposta leva `Cache-Control`. A outra saída honesta é manter o catálogo público em REST.", "HTTP caching needs a stable key: the GET method and the URL. **Persisted queries** give GraphQL that: the client sends the hash of an already registered query, and the response carries `Cache-Control`. The other honest option is to keep the public catalogue on REST."),
     [L("Qual é a chave que uma CDN usa para guardar uma resposta?", "What key does a CDN use to store a response?"), L("Ela precisa de GET e de uma URL diferente para cada consulta.", "It needs GET and a different URL for each query.")]),
  L("GraphQL dá ao cliente o poder de escolher a consulta; o servidor paga com **lote, limites de profundidade e custo, e autorização por campo**.", "GraphQL gives the client the power to choose the query; the server pays with **batching, depth and cost limits, and per-field authorisation**."),
  [escolha(L("Uma lista de 50 pedidos com o cliente de cada um, sem DataLoader, faz quantas consultas?", "A list of 50 orders with each one's customer, without DataLoader, makes how many queries?"),
     [(L("2: uma para pedidos, outra para clientes", "2: one for orders, one for customers"), False, L("Essa é a conta com DataLoader.", "That's the count with DataLoader.")),
      (L("50: uma por pedido, já com o cliente", "50: one per order, customer included"), False, L("Esqueceu a consulta da lista.", "It forgets the list query.")),
      (L("51: a lista e mais uma por cliente", "51: the list and one more per customer"), True, L("Isso: N+1, com N = 50.", "Right: N+1, with N = 50."))],
     L("Sem lote, 1 + 50 = 51.", "Without batching, 1 + 50 = 51."), [L("Conte a lista e os itens.", "Count the list and the items."), L("N+1, com N = 50.", "N+1, with N = 50.")])],
  resumo=L("O GraphQL novo gera 141 consultas por tela e aceita uma consulta de 30 níveis que trava o portão.", "The new GraphQL fires 141 queries per screen and accepts a 30-level query that freezes the gate.")))

M.append(missao("m10b", 10, L("Quatro clientes, quatro interfaces", "Four clients, four interfaces"), "tico",
  L("A Colônia Atlas abre quatro frentes no mesmo trimestre: 40 colônias parceiras vão integrar pedidos de folha por conta própria, cada uma com sua linguagem; o app móvel novo tem 14 telas que mudam a cada sprint; estoque e rotas trocam 9.000 chamadas por segundo entre si; e os parceiros querem saber quando um pedido muda de estado sem perguntar a cada 30 segundos. O Tico propõe: “GraphQL para tudo, assim só mantemos uma coisa.”",
    "Atlas Colony opens four fronts in the same quarter: 40 partner colonies will integrate leaf orders on their own, each in its own language; the new mobile app has 14 screens that change every sprint; inventory and routing exchange 9,000 calls per second; and partners want to know when an order changes state without asking every 30 seconds. Tico suggests: “GraphQL for everything, so we only maintain one thing.”"),
  L("Não existe interface melhor em geral, existe a que encaixa em quem consome. **REST** é o mais fácil para parceiros externos: qualquer linguagem e curl servem, há cache HTTP e ferramentas maduras como OpenAPI. **GraphQL**, muitas vezes num **BFF** (backend for frontend) mantido pelo time do app, serve telas variadas que mudam rápido, ao custo de cache e proteção mais trabalhosos. **gRPC** (Protobuf sobre HTTP/2) dá contrato tipado, mensagens compactas, streaming e prazos entre serviços internos, mas não roda direto no navegador e é pior de inspecionar com curl. **Webhooks e eventos** invertem a direção: quem muda avisa. Webhook serve de servidor para servidor; para uma tela aberta no navegador ou no app, a mudança chega por **SSE** (Server-Sent Events, só do servidor para o cliente) ou **WebSocket** (nos dois sentidos), ou por push móvel com o app fechado. Escolha se defende com custos e ganhos: ferramentas, cache, versionamento e a curva da equipe.",
    "There's no best interface in general, only the one that fits whoever consumes it. **REST** is the easiest for external partners: any language and curl will do, there's HTTP caching and mature tooling like OpenAPI. **GraphQL**, often in a **BFF** (backend for frontend) owned by the app team, serves varied screens that change fast, at the cost of harder caching and protection. **gRPC** (Protobuf over HTTP/2) gives a typed contract, compact messages, streaming and deadlines between internal services, but doesn't run directly in the browser and is harder to inspect with curl. **Webhooks and events** flip the direction: whoever changes, tells. A webhook works server to server; for a screen open in a browser or app, the change arrives over **SSE** (Server-Sent Events, server to client only) or **WebSocket** (both ways), or as a mobile push when the app is closed. A choice is defended with costs and gains: tooling, caching, versioning and the team's learning curve."),
  [termo(L("BFF", "BFF"), L("Backend for frontend: uma camada feita para um cliente específico, como o app, mantida por quem faz o app.", "Backend for frontend: a layer built for one specific client, such as the app, owned by the people who build the app.")),
   termo(L("gRPC", "gRPC"), L("Chamadas de procedimento remoto com contrato em Protobuf, sobre HTTP/2.", "Remote procedure calls with a Protobuf contract, over HTTP/2.")),
   termo(L("Polling", "Polling"), L("Perguntar de tempos em tempos se algo mudou.", "Asking every so often whether something has changed."))],
  [classificar(L("Para cada necessidade, qual interface você defenderia na reunião?", "For each need, which interface would you argue for in the meeting?"),
     [("rest", L("REST público", "Public REST")), ("gql", L("GraphQL / BFF", "GraphQL / BFF")), ("grpc", L("gRPC", "gRPC")), ("evt", L("Webhook / evento", "Webhook / event")), ("push", L("SSE / WebSocket", "SSE / WebSocket"))],
     [(L("40 colônias integram pedidos, cada uma na sua linguagem", "40 colonies integrate orders, each in its own language"), "rest"),
      (L("Catálogo público que a CDN precisa guardar em cache", "Public catalogue the CDN needs to cache"), "rest"),
      (L("App com 14 telas que pedem combinações diferentes de dados", "App with 14 screens asking for different combinations of data"), "gql"),
      (L("Painel web que junta 5 serviços internos em cada tela", "Web dashboard that joins 5 internal services on every screen"), "gql"),
      (L("Estoque e rotas, 9.000 chamadas/s, mesma equipe", "Inventory and routing, 9,000 calls/s, same team"), "grpc"),
      (L("Avisar o parceiro quando o pedido muda de estado", "Tell the partner when the order changes state"), "evt"),
      (L("Tela de rastreio ao vivo no app, com a formiga entregadora andando no mapa", "Live tracking screen in the app, with the delivery ant moving on the map"), "push")],
     L("Para fora, REST: barreira de entrada baixa e cache HTTP. Para telas que mudam muito, GraphQL num BFF. Por dentro, com tráfego alto e as duas pontas sob controle, gRPC. Para avisar outro servidor, webhook; para empurrar a mudança até uma tela aberta, SSE ou WebSocket, porque o app não tem URL pública para receber webhook. Uma API madura costuma ter mais de uma dessas, cada uma onde se paga.", "Outwards, REST: low barrier to entry and HTTP caching. For screens that change a lot, GraphQL in a BFF. Inside, with high traffic and both ends under your control, gRPC. To notify another server, a webhook; to push the change to an open screen, SSE or WebSocket, because the app has no public URL to receive a webhook. A mature API usually has more than one of these, each where it pays off."),
     [L("Quem é o consumidor: externo, uma tela, outro serviço seu?", "Who is the consumer: external, a screen, another service of yours?"), L("Quem controla as duas pontas pode usar gRPC; parceiro externo, quase nunca.", "Whoever controls both ends can use gRPC; an external partner almost never.")]),
   numero(L("Os 40 parceiros fazem polling de `GET /pedidos?mudou_desde=...` a cada 30 s, o dia inteiro. Quantas chamadas por dia isso gera?", "The 40 partners poll `GET /pedidos?mudou_desde=...` every 30 s, all day long. How many calls a day does that generate?"),
     115200, L("Um dia tem 86.400 s, ou seja, 2.880 consultas de 30 em 30 s por parceiro. 40 × 2.880 = **115.200** chamadas. Com 1.500 pedidos por dia e uns 3 estados cada, webhooks seriam cerca de 4.500 avisos: a grande maioria do polling volta vazia.", "A day has 86,400 s, so 2,880 polls every 30 s per partner. 40 × 2,880 = **115,200** calls. With 1,500 orders a day and about 3 states each, webhooks would be around 4,500 notifications: the vast majority of polls come back empty."),
     [L("Quantas janelas de 30 s cabem em 24 horas?", "How many 30 s windows fit in 24 hours?"), L("86.400 ÷ 30 = 2.880; depois vezes 40 parceiros.", "86,400 ÷ 30 = 2,880; then times 40 partners.")],
     tolerancia=0.5, dica_erro=L("Confira: 24 h × 3.600 s ÷ 30 s, vezes 40.", "Check: 24 h × 3,600 s ÷ 30 s, times 40.")),
   escolha(L("Por que “GraphQL para os 40 parceiros externos” é a parte mais arriscada da proposta do Tico?", "Why is “GraphQL for the 40 external partners” the riskiest part of Tico's proposal?"),
     [(L("GraphQL não aceita autenticação por token Bearer no cabeçalho", "GraphQL doesn't accept Bearer token authentication in a header"), False, L("Aceita: o token vai no cabeçalho Authorization como em qualquer API HTTP.", "It does: the token goes in the Authorization header like any HTTP API.")),
      (L("Quem escreve as consultas é gente que você não controla", "The people writing queries are people you don't control"), True, L("Isso: custo e profundidade viram defesa obrigatória, o cache HTTP simples some e cada parceiro paga a curva de aprendizado.", "Yes: cost and depth become mandatory defences, simple HTTP caching goes away and every partner pays the learning curve.")),
      (L("GraphQL é mais lento que REST em qualquer caso", "GraphQL is slower than REST in every case"), False, L("Não há regra geral de velocidade; para a tela do app, ele até corta idas e voltas.", "There's no general speed rule; for the app's screen it even cuts round trips."))],
     L("No app, o time que escreve as consultas é o mesmo que mantém o BFF. Com parceiros, as consultas vêm de fora: você precisa de limite de custo, consultas persistidas ou listas permitidas, e perde o cache por URL. Para integração externa, REST com OpenAPI costuma custar menos para os dois lados.", "In the app, the team writing the queries is the same one maintaining the BFF. With partners, the queries come from outside: you need cost limits, persisted queries or allow-lists, and you lose caching by URL. For external integration, REST with OpenAPI usually costs both sides less."),
     [L("Quem escreve as consultas em cada caso?", "Who writes the queries in each case?"), L("Compare o time do app com 40 equipes de fora.", "Compare the app team with 40 outside teams.")]),
   escolha(L("O Tico quer que o painel web chame o estoque direto em gRPC, do navegador. Qual é o obstáculo real?", "Tico wants the web dashboard to call inventory directly over gRPC, from the browser. What's the real obstacle?"),
     [(L("O navegador não fala gRPC puro; exige gRPC-Web", "Browsers don't speak plain gRPC; it needs gRPC-Web"), True, L("Isso: o navegador não dá controle dos frames HTTP/2 e dos trailers que o gRPC usa; é preciso gRPC-Web com um proxy ou um BFF no meio.", "Right: the browser doesn't expose the HTTP/2 frames and trailers gRPC relies on; you need gRPC-Web with a proxy or a BFF in between.")),
      (L("gRPC exige a mesma linguagem de programação nos dois lados", "gRPC requires the same programming language on both sides"), False, L("Não: o .proto gera clientes e servidores em várias linguagens.", "No: the .proto generates clients and servers in many languages.")),
      (L("Protobuf é texto e acaba maior que o JSON", "Protobuf is text and ends up bigger than JSON"), False, L("É o contrário: Protobuf é binário e costuma ser bem menor.", "It's the opposite: Protobuf is binary and is usually much smaller."))],
     L("gRPC brilha entre serviços: contrato tipado, binário compacto, prazos propagados. Na borda com navegadores, ele exige gRPC-Web e um proxy, e o plantão perde o conforto de testar com curl. Daí o padrão comum: gRPC por dentro, REST ou BFF na borda.", "gRPC shines between services: typed contract, compact binary, propagated deadlines. At the edge with browsers, it needs gRPC-Web and a proxy, and on-call loses the comfort of testing with curl. Hence the common pattern: gRPC inside, REST or a BFF at the edge."),
     [L("O que o navegador expõe do HTTP/2 para o seu código?", "What does the browser expose of HTTP/2 to your code?"), L("Pense em trailers e frames: o fetch não os entrega.", "Think about trailers and frames: fetch doesn't hand them over.")]),
   multipla(L("A equipe vai manter um GraphQL para o app. Quais custos entram honestamente na conta?", "The team will maintain a GraphQL for the app. Which costs honestly go into the estimate?"),
     [(L("Limite de profundidade e de custo por consulta", "Depth and cost limits per query"), True),
      (L("DataLoader e monitoria por campo e por resolver", "DataLoader and per-field, per-resolver monitoring"), True),
      (L("Depreciar campos com @deprecated e medir quem ainda os usa", "Deprecating fields with @deprecated and measuring who still uses them"), True),
      (L("Uma nova versão na URL a cada mudança no esquema", "A new version in the URL for every schema change"), False),
      (L("Cache por URL na CDN, sem nenhum trabalho extra", "URL caching at the CDN, with no extra work"), False)],
     L("GraphQL costuma evoluir sem versões na URL: acrescenta campos e deprecia os antigos com `@deprecated`, medindo o uso por campo antes de remover. O cache por URL não vem de graça (precisa de consultas persistidas por GET). Limites e DataLoader são parte do preço de deixar o cliente escolher a consulta.", "GraphQL usually evolves without URL versions: it adds fields and deprecates old ones with `@deprecated`, measuring per-field usage before removing them. URL caching doesn't come free (it needs persisted queries over GET). Limits and DataLoader are part of the price of letting the client pick the query."),
     [L("Como um esquema GraphQL costuma evoluir: versões ou depreciação de campos?", "How does a GraphQL schema usually evolve: versions or field deprecation?"), L("Duas opções são vantagens que o GraphQL não tem de graça.", "Two options are advantages GraphQL doesn't get for free.")]),
   bancada(L("Monte a proposta para a reunião: uma interface para cada frente, e rode os quatro cenários do trimestre.", "Put together the proposal for the meeting: one interface per front, and run the quarter's four scenarios."),
     [("parceiros", L("Integração das colônias parceiras", "Partner colony integration"), [("rest", L("REST + OpenAPI", "REST + OpenAPI")), ("graphql", L("GraphQL público", "Public GraphQL")), ("grpc", L("gRPC público", "Public gRPC"))]),
      ("app", L("App móvel", "Mobile app"), [("rest_fixo", L("REST de recursos; o app compõe", "Resource REST; the app composes")), ("bff", L("BFF GraphQL do time do app", "App team's GraphQL BFF"))]),
      ("interno", L("Estoque ↔ rotas", "Inventory ↔ routing"), [("json", L("REST com JSON", "REST with JSON")), ("grpc", L("gRPC com Protobuf", "gRPC with Protobuf"))]),
      ("avisos", L("Mudança de estado do pedido", "Order state changes"), [("polling", L("parceiros consultam a cada 30 s", "partners poll every 30 s")), ("webhook", L("webhook assinado + GET para conferir", "signed webhook + GET to confirm"))])],
     {"parceiros": "graphql", "app": "bff", "interno": "json", "avisos": "polling"},
     [teste(L("A Colônia Boreal integra com PHP e curl", "Boreal Colony integrates with PHP and curl"), "Boreal: equipe de 2 pessoas, PHP, sem gerador de código, proxy corporativo",
        [caso({"parceiros": "graphql"}, L("Integrou em 3 semanas. Às 03h, uma consulta dela de custo 9.000 sem paginação derrubou o jardim.", "Integrated in 3 weeks. At 03:00, one of its queries, cost 9,000 with no pagination, took the garden down."), False),
         caso({"parceiros": "grpc"}, L("Precisa gerar código a partir do .proto e o proxy corporativo não deixa passar gRPC. Desistiu e abriu chamado.", "It has to generate code from the .proto and the corporate proxy won't let gRPC through. Gave up and opened a ticket."), False),
         caso({}, L("200 OK · copiou os exemplos do OpenAPI e integrou em 2 dias. Listagens em cache na CDN.", "200 OK · copied the OpenAPI examples and integrated in 2 days. Listings cached at the CDN."), True)]),
      teste(L("Tela nova do app (sprint 14)", "New app screen (sprint 14)"), "Tela de rastreio: pedido + 3 últimos eventos + nome do motorista + previsão",
        [caso({"app": "rest_fixo"}, L("7 chamadas em série no 4G, 2,1 s. O time do app pediu um endpoint novo ao time do portão e esperou 2 sprints.", "7 sequential calls over 4G, 2.1 s. The app team asked the gate team for a new endpoint and waited 2 sprints."), False),
         caso({}, L("1 chamada, 4 KB em vez de 38 KB. O time do app mudou a consulta no próprio BFF, sem esperar ninguém.", "1 call, 4 KB instead of 38 KB. The app team changed the query in its own BFF, without waiting for anyone."), True)]),
      teste(L("Estoque ↔ rotas no pico (9.000/s)", "Inventory ↔ routing at peak (9,000/s)"), "rotas → estoque.ReservarVaga(...) · 9.000 chamadas/s",
        [caso({"interno": "json"}, L("p99 41 ms, 30% da CPU serializando JSON. Um campo renomeado só apareceu em produção, às 14h.", "p99 41 ms, 30% of CPU serialising JSON. A renamed field only showed up in production, at 14:00."), False),
         caso({}, L("p99 9 ms. Mudar o tipo de um campo no .proto quebra o build do outro lado antes do deploy. Prazo propagado por chamada.", "p99 9 ms. Changing a field's type in the .proto breaks the other side's build before deploy. Deadline propagated per call."), True)]),
      teste(L("Parceiro quer saber da mudança de estado", "Partner wants to know about state changes"), "1.500 pedidos/dia × ~3 mudanças de estado · 40 parceiros",
        [caso({"avisos": "polling"}, L("115.200 chamadas/dia, quase todas vazias. O aviso chega até 30 s depois.", "115,200 calls/day, almost all empty. The notice arrives up to 30 s late."), False),
         caso({}, L("~4.500 webhooks/dia, assinados com HMAC. O parceiro confirma com GET /pedidos/{id} quando precisa.", "~4,500 webhooks/day, signed with HMAC. The partner confirms with GET /pedidos/{id} when it needs to."), True)])],
     {"parceiros": "rest", "app": "bff", "interno": "grpc", "avisos": "webhook"},
     L("Cada frente tem um consumidor diferente. Parceiros externos: REST com OpenAPI, barreira baixa e cache. App: GraphQL num BFF, onde quem escreve a consulta é quem a mantém. Interno de alta taxa: gRPC, contrato tipado e binário. Mudança de estado: webhook, que inverte a direção e corta o polling vazio. “Uma coisa só para tudo” economiza na reunião e custa em cada integração.", "Each front has a different consumer. External partners: REST with OpenAPI, low barrier and caching. App: GraphQL in a BFF, where whoever writes the query also maintains it. High-rate internal: gRPC, typed contract and binary. State changes: webhook, which flips the direction and cuts the empty polling. “One thing for everything” saves time in the meeting and costs it in every integration."),
     [L("Para cada frente, pergunte: quem consome e quem controla as duas pontas?", "For each front, ask: who consumes it and who controls both ends?"), L("Só uma frente fica como o Tico propôs: a do app.", "Only one front stays as Tico proposed: the app's.")])],
  escolha(L("Uma colônia de pesquisa quer exportar 2 milhões de registros de pedidos toda noite. Qual interface você propõe?", "A research colony wants to export 2 million order records every night. Which interface do you propose?"),
     [(L("GraphQL, para ela escolher exatamente os campos", "GraphQL, so it can pick exactly the fields"), False, L("Uma consulta com 2 milhões de nós estoura qualquer limite de custo sensato, e paginar isso por GraphQL é lento.", "A query with 2 million nodes blows any sensible cost limit, and paginating that through GraphQL is slow.")),
      (L("Um webhook para cada pedido, para ela montar a base aos poucos", "A webhook for every single order, so it builds the dataset gradually"), False, L("Vira 2 milhões de entregas, com falhas e reenvios para tratar, para algo que ela só quer de noite.", "That's 2 million deliveries, with failures and retries to handle, for something it only wants at night.")),
      (L("Job assíncrono que gera um arquivo e avisa quando fica pronto", "An async job that builds a file and notifies when it's ready"), True, L("Isso: `POST /exportacoes` devolve 202 com Location, o job gera o arquivo, e um webhook (ou o status) avisa onde baixar.", "Yes: `POST /exportacoes` returns 202 with Location, the job builds the file, and a webhook (or the status) says where to download it."))],
     L("Volume grande e sem pressa não combina com nenhuma interface de pedido a pedido. O padrão é exportação assíncrona: 202 Accepted, um recurso de status e um arquivo para baixar, de preferência com link temporário.", "Large volume with no urgency doesn't fit any request-by-request interface. The pattern is asynchronous export: 202 Accepted, a status resource and a file to download, ideally with a temporary link."),
     [L("Ela precisa dos dados em milissegundos ou até de manhã?", "Does it need the data in milliseconds or by the morning?"), L("Pense em 202, Location e um arquivo.", "Think 202, Location and a file.")]),
  L("Escolha a interface por **quem consome** e pelo custo de manter: REST para fora, BFF para telas, gRPC por dentro, eventos para avisar.", "Choose the interface by **who consumes it** and the cost of maintaining it: REST outwards, a BFF for screens, gRPC inside, events to notify."),
  [escolha(L("Dois serviços internos da mesma equipe trocam milhares de chamadas por segundo. Qual interface faz mais sentido?", "Two internal services owned by the same team exchange thousands of calls per second. Which interface makes most sense?"),
     [(L("GraphQL, para cada chamada escolher campos", "GraphQL, so each call can pick fields"), False, L("Custo de resolver e de parsing sem ganho: as duas pontas já sabem o que precisam.", "Resolver and parsing overhead with no gain: both ends already know what they need.")),
      (L("gRPC, com contrato Protobuf e prazos", "gRPC, with a Protobuf contract and deadlines"), True, L("Isso: binário, tipado, com deadline.", "Right: binary, typed, with deadlines.")),
      (L("Webhooks nos dois sentidos", "Webhooks in both directions"), False, L("Webhook avisa mudança; não serve para pergunta e resposta síncrona.", "A webhook announces changes; it doesn't do synchronous request and response."))],
     L("Por dentro e com volume, gRPC.", "Inside and at volume, gRPC."), [L("Quem controla as duas pontas?", "Who controls both ends?"), L("Contrato tipado e binário.", "Typed contract and binary.")])],
  resumo=L("O Tico quer GraphQL para tudo, mas parceiros, app, serviços internos e avisos têm necessidades diferentes.", "Tico wants GraphQL for everything, but partners, the app, internal services and notifications have different needs.")))

# ---------- m10c · Oficina: o resolvedor escrito à mão ----------
_JARDIM10 = r"""// ---- Jardim de fungo (não mexa): cada chamada é UMA consulta, contada em ctx.dados.consultas ----
function buscarPedidos(ctx, n) {
  ctx.dados.consultas = (ctx.dados.consultas || 0) + 1;
  return ctx.dados.pedidos.slice(0, n);
}
function buscarColonias(ctx, ids) {
  ctx.dados.consultas = (ctx.dados.consultas || 0) + 1;
  ctx.dados.chavesBuscadas = (ctx.dados.chavesBuscadas || 0) + ids.length;
  const achadas = {};
  for (const id of ids) if (ctx.dados.colonias[id]) achadas[id] = ctx.dados.colonias[id];
  return achadas;
}
"""

_PEDIDOS10 = [
  {"id": "4512", "item": "semente", "qtd": 12, "colonia_id": "boreal", "nota_interna": "atrasa pagamento desde março"},
  {"id": "4513", "item": "folha", "qtd": 40, "colonia_id": "brejo", "nota_interna": ""},
  {"id": "4514", "item": "semente", "qtd": 5, "colonia_id": "boreal", "nota_interna": ""},
  {"id": "4515", "item": "resina", "qtd": 2, "colonia_id": "cupim", "nota_interna": "pediu desconto de 40%"},
  {"id": "4516", "item": "folha", "qtd": 18, "colonia_id": "brejo", "nota_interna": ""},
]
_COLONIAS10 = {
  "boreal": {"id": "boreal", "nome": "Colônia Boreal", "regiao": "norte", "contato": "compras@boreal.col"},
  "brejo": {"id": "brejo", "nome": "Estação Brejo", "regiao": "norte", "contato": "app@brejo.col"},
  "cupim": {"id": "cupim", "nome": "Colônia Cupim", "regiao": "norte", "contato": "fila@cupim.col"},
}

def _dados10(**extra):
    return {"pedidos": [dict(p) for p in _PEDIDOS10], "colonias": {k: dict(v) for k, v in _COLONIAS10.items()}, "consultas": 0, "chavesBuscadas": 0, **extra}

def _consulta10(campos, primeiros=None):
    q = {"campos": campos}
    if primeiros is not None: q["primeiros"] = primeiros
    return {"metodo": "POST", "rota": "/consulta", "cabecalhos": {"Content-Type": "application/json"}, "corpo": {"pedidos": q}}

def _fundo10(niveis):
    """consulta com `niveis` níveis de objeto: pedidos → colonia → pedidos → colonia ..."""
    campos = ["id"]
    for i in range(niveis - 1, 0, -1):
        campos = [{"colonia": {"campos": campos}}] if i % 2 == 1 else [{"pedidos": {"primeiros": 2, "campos": campos}}]
    return campos

_LOTE10_INI = _JARDIM10 + r"""
// POST /consulta
// corpo: {"pedidos": {"primeiros": 5, "campos": ["id", "qtd", {"colonia": {"campos": ["nome"]}}]}}
function tratar(pedido, ctx) {
  const { primeiros = 10, campos } = pedido.corpo.pedidos;
  const lista = buscarPedidos(ctx, primeiros);
  const querColonia = campos.some((c) => typeof c === "object" && c.colonia);
  const saida = lista.map((p) => {
    const linha = { ...p }; // TODO: devolver só os campos pedidos, na ordem pedida
    if (querColonia) {
      // TODO: isto faz uma consulta por pedido (N+1). Junte as colônias e busque uma vez só.
      linha.colonia = buscarColonias(ctx, [p.colonia_id])[p.colonia_id];
    }
    return linha;
  });
  return { status: 200, cabecalhos: { "content-type": "application/graphql-response+json" }, corpo: { data: { pedidos: saida } } };
}
"""

_LOTE10_SOL = _JARDIM10 + r"""
function projetar(registro, nomes) {
  const saida = {};
  for (const nome of nomes) saida[nome] = registro[nome] ?? null;
  return saida;
}

function tratar(pedido, ctx) {
  const { primeiros = 10, campos } = pedido.corpo.pedidos;
  const escalares = campos.filter((c) => typeof c === "string");
  const rel = campos.find((c) => typeof c === "object" && c.colonia);
  const lista = buscarPedidos(ctx, primeiros);

  // DataLoader na mão: junta as chaves do nível inteiro, sem repetir, e busca uma vez só
  const colonias = rel ? buscarColonias(ctx, [...new Set(lista.map((p) => p.colonia_id))]) : {};

  const errors = [];
  const saida = lista.map((p, i) => {
    const linha = projetar(p, escalares);
    if (rel) {
      const c = colonias[p.colonia_id];
      linha.colonia = c ? projetar(c, rel.colonia.campos) : null;
      if (!c) errors.push({ message: `colônia ${p.colonia_id} não encontrada`, path: ["pedidos", i, "colonia"], extensions: { code: "NAO_ENCONTRADO" } });
    }
    return linha;
  });
  const corpo = { data: { pedidos: saida } };
  if (errors.length) corpo.errors = errors;
  return { status: 200, cabecalhos: { "content-type": "application/graphql-response+json" }, corpo };
}
"""

_EXECUTOR10 = _JARDIM10 + r"""function buscarPedidosDasColonias(ctx, ids, n) {
  ctx.dados.consultas = (ctx.dados.consultas || 0) + 1;
  const porColonia = {};
  for (const id of ids) porColonia[id] = ctx.dados.pedidos.filter((p) => p.colonia_id === id).slice(0, n);
  return porColonia;
}

// Esquema público: null = campo escalar; objeto = relação (lista ou não)
const ESQUEMA = {
  Pedido: { id: null, item: null, qtd: null, colonia: { tipo: "Colonia", lista: false } },
  Colonia: { id: null, nome: null, regiao: null, pedidos: { tipo: "Pedido", lista: true } },
};

// Executor que já funciona (um lote por nível). Ele confia no que recebe: não valida nada.
function resolver(ctx, tipo, registros, campos) {
  const saidas = registros.map(() => ({}));
  for (const c of campos) {
    if (typeof c === "string") { registros.forEach((r, i) => (saidas[i][c] = r[c] ?? null)); continue; }
    const [nome, sub] = Object.entries(c)[0];
    if (tipo === "Pedido" && nome === "colonia") {
      const mapa = buscarColonias(ctx, [...new Set(registros.map((r) => r.colonia_id))]);
      const filhos = registros.map((r) => mapa[r.colonia_id]);
      const resolvidos = resolver(ctx, "Colonia", filhos.filter(Boolean), sub.campos);
      let k = 0;
      filhos.forEach((f, i) => (saidas[i].colonia = f ? resolvidos[k++] : null));
    } else if (tipo === "Colonia" && nome === "pedidos") {
      const mapa = buscarPedidosDasColonias(ctx, registros.map((r) => r.id), sub.primeiros ?? 50);
      const resolvidos = resolver(ctx, "Pedido", registros.flatMap((r) => mapa[r.id]), sub.campos);
      let k = 0;
      registros.forEach((r, i) => (saidas[i].pedidos = mapa[r.id].map(() => resolvidos[k++])));
    }
  }
  return saidas;
}

function executar(ctx, consulta) {
  const lista = buscarPedidos(ctx, consulta.primeiros ?? 50);
  return { status: 200, cabecalhos: { "content-type": "application/graphql-response+json" }, corpo: { data: { pedidos: resolver(ctx, "Pedido", lista, consulta.campos) } } };
}
"""

_LIMITES10_INI = _EXECUTOR10 + r"""
const LIMITE_PROFUNDIDADE = 3;
const LIMITE_CUSTO = 200;

// POST /consulta
function tratar(pedido, ctx) {
  // TODO: recusar com 400 e {errors: [{message, extensions: {code}}]}, SEM executar nada:
  //   corpo inválido (CORPO_INVALIDO), campo fora do ESQUEMA (CAMPO_DESCONHECIDO),
  //   profundidade acima de 3 (PROFUNDIDADE_EXCEDIDA) e custo acima de 200 (CUSTO_EXCEDIDO)
  return executar(ctx, pedido.corpo.pedidos);
}
"""

_LIMITES10_SOL = _EXECUTOR10 + r"""
const LIMITE_PROFUNDIDADE = 3;
const LIMITE_CUSTO = 200;
const LISTA_SEM_LIMITE = 50; // lista sem primeiros conta o máximo

function recusar(code, message) {
  return { status: 400, cabecalhos: { "content-type": "application/graphql-response+json" }, corpo: { errors: [{ message, extensions: { code } }] } };
}

// Mede UM registro do tipo: custo (objetos que podem voltar) e profundidade (níveis de objeto).
function medir(tipo, campos) {
  if (!Array.isArray(campos)) throw { code: "CORPO_INVALIDO", message: `campos de ${tipo} precisa ser uma lista` };
  let custo = 1, profundidade = 1;
  for (const c of campos) {
    if (typeof c === "string") {
      if (!Object.hasOwn(ESQUEMA[tipo], c) || ESQUEMA[tipo][c] !== null) throw { code: "CAMPO_DESCONHECIDO", message: `${tipo}.${c} não existe` };
      continue;
    }
    for (const [nome, sub] of Object.entries(c || {})) {
      const rel = Object.hasOwn(ESQUEMA[tipo], nome) ? ESQUEMA[tipo][nome] : null;
      if (!rel) throw { code: "CAMPO_DESCONHECIDO", message: `${tipo}.${nome} não é uma relação` };
      const filho = medir(rel.tipo, sub && sub.campos);
      custo += (rel.lista ? sub.primeiros ?? LISTA_SEM_LIMITE : 1) * filho.custo;
      profundidade = Math.max(profundidade, 1 + filho.profundidade);
    }
  }
  return { custo, profundidade };
}

function tratar(pedido, ctx) {
  const consulta = pedido.corpo && pedido.corpo.pedidos;
  if (!consulta || typeof consulta !== "object") return recusar("CORPO_INVALIDO", 'esperado {"pedidos": {"campos": [...]}}');
  let medida;
  try {
    medida = medir("Pedido", consulta.campos);
  } catch (e) {
    if (e && e.code) return recusar(e.code, e.message);
    throw e;
  }
  if (medida.profundidade > LIMITE_PROFUNDIDADE) return recusar("PROFUNDIDADE_EXCEDIDA", `profundidade ${medida.profundidade} excede o limite ${LIMITE_PROFUNDIDADE}`);
  const custo = (consulta.primeiros ?? LISTA_SEM_LIMITE) * medida.custo;
  if (custo > LIMITE_CUSTO) return recusar("CUSTO_EXCEDIDO", `custo ${custo} excede o limite ${LIMITE_CUSTO}`);
  return executar(ctx, consulta); // só agora o jardim é tocado
}
"""

_AUTZ10_BASE = _JARDIM10 + r"""function projetar(registro, nomes) {
  const saida = {};
  for (const nome of nomes) saida[nome] = registro[nome] ?? null;
  return saida;
}
"""

_AUTZ10_INI = _AUTZ10_BASE + r"""
// POST /consulta  ·  Authorization: Bearer <token>  ·  ctx.dados.tokens[token] = id da colônia que chama
// Quadro da rota norte: toda colônia da rota vê os pedidos da rota. Regra nova: colonia.contato só para a própria colônia.
function tratar(pedido, ctx) {
  // TODO: 401 sem token válido, sem tocar no jardim
  const { primeiros = 10, campos } = pedido.corpo.pedidos;
  const escalares = campos.filter((c) => typeof c === "string");
  const rel = campos.find((c) => typeof c === "object" && c.colonia);
  const lista = buscarPedidos(ctx, primeiros);
  const colonias = rel ? buscarColonias(ctx, [...new Set(lista.map((p) => p.colonia_id))]) : {};
  const saida = lista.map((p) => {
    const linha = projetar(p, escalares);
    if (rel) linha.colonia = projetar(colonias[p.colonia_id], rel.colonia.campos); // TODO: contato só da própria colônia
    return linha;
  });
  return { status: 200, cabecalhos: { "content-type": "application/graphql-response+json" }, corpo: { data: { pedidos: saida } } };
}
"""

_AUTZ10_SOL = _AUTZ10_BASE + r"""
function tratar(pedido, ctx) {
  const auth = pedido.cabecalhos.authorization || "";
  const token = auth.startsWith("Bearer ") ? auth.slice(7) : "";
  const quem = Object.hasOwn(ctx.dados.tokens, token) ? ctx.dados.tokens[token] : null;
  if (!quem) {
    return { status: 401, cabecalhos: { "www-authenticate": 'Bearer realm="atlas"', "content-type": "application/problem+json" },
             corpo: { type: "about:blank", title: "Token ausente ou inválido", status: 401 } };
  }
  const { primeiros = 10, campos } = pedido.corpo.pedidos;
  const escalares = campos.filter((c) => typeof c === "string");
  const rel = campos.find((c) => typeof c === "object" && c.colonia);
  const lista = buscarPedidos(ctx, primeiros);
  const colonias = rel ? buscarColonias(ctx, [...new Set(lista.map((p) => p.colonia_id))]) : {};
  const errors = [];
  const saida = lista.map((p, i) => {
    const linha = projetar(p, escalares);
    if (rel) {
      const c = colonias[p.colonia_id];
      const visivel = projetar(c, rel.colonia.campos);
      // autorização no campo, por objeto: o pedido aparece, o contato de outra colônia não
      if ("contato" in visivel && c.id !== quem) {
        visivel.contato = null;
        errors.push({ message: "contato só é visível para a própria colônia", path: ["pedidos", i, "colonia", "contato"], extensions: { code: "FORBIDDEN" } });
      }
      linha.colonia = visivel;
    }
    return linha;
  });
  const corpo = { data: { pedidos: saida } };
  if (errors.length) corpo.errors = errors;
  return { status: 200, cabecalhos: { "content-type": "application/graphql-response+json" }, corpo };
}
"""

def _com_token10(token, campos, primeiros=None):
    p = _consulta10(campos, primeiros)
    if token: p["cabecalhos"]["Authorization"] = "Bearer " + token
    return p

M.append(missao("m10c", 10, L("O resolvedor que você escreve", "The resolver you write"), "ruth",
  L("Segunda depois da consulta de 30 níveis. A Dona Ruth chama a equipe do portão: “Configurar o GraphQL da Brejo vocês já sabem. Agora quero ver escrever.” O quadro de entregas da rota norte vai ganhar um mini resolvedor próprio, sem biblioteca: o app manda em `POST /consulta` um JSON com os campos que quer, e o portão responde só aquilo. Na versão do Tico, abrir o quadro com 50 pedidos de 7 colônias fazia 51 consultas ao jardim, e um teste pediu o campo `nota_interna`, que nem está no esquema público, e recebeu “atrasa pagamento desde março”.",
    "The Monday after the 30-level query. Ruth calls the gate team over: “You already know how to configure Brejo's GraphQL. Now I want to see you write one.” The northern route's delivery board is getting its own small resolver, no library: the app sends `POST /consulta` with JSON describing the fields it wants, and the gate returns just that. In Tico's version, opening the board with 50 orders from 7 colonies made 51 queries to the garden, and one test asked for the `nota_interna` field, which isn't even in the public schema, and got back “late payer since March”."),
  L("Um resolvedor recebe a **forma** pedida e preenche nível por nível. Para não cair no N+1, cada nível **junta as chaves** de todos os registros, tira as repetidas e faz **uma** busca; é o que o DataLoader faz por você. Tudo o que o cliente controla é validado **antes de executar**: cada campo precisa estar no **esquema público** (o registro do banco tem mais coisa do que a API promete), e a profundidade e o **custo** são calculados só olhando a estrutura, contando o máximo quando a lista não diz `primeiros`. Erro de pedido (corpo inválido, campo desconhecido, limite estourado) volta como 4xx sem `data`, como em `application/graphql-response+json`. Erro de um campo não derruba o resto: o campo vira `null` e entra em `errors` com o `path` exato, e a resposta segue 200 com os dados parciais.",
    "A resolver takes the requested **shape** and fills it in level by level. To avoid N+1, each level **gathers the keys** of every record, drops duplicates and does **one** fetch; that's what DataLoader does for you. Everything the client controls is validated **before executing**: each field has to be in the **public schema** (the database row holds more than the API promises), and depth and **cost** are worked out from the structure alone, counting the maximum when a list doesn't say `primeiros`. A request error (invalid body, unknown field, limit exceeded) comes back as a 4xx with no `data`, as with `application/graphql-response+json`. A field error doesn't bring down the rest: the field becomes `null` and goes into `errors` with its exact `path`, and the response stays 200 with partial data."),
  [termo(L("Lote por nível", "Per-level batch"), L("Juntar as chaves de todos os registros de um nível, sem repetir, e buscar tudo numa consulta só.", "Gathering the keys of every record on one level, without duplicates, and fetching them all in a single query.")),
   termo(L("Esquema público", "Public schema"), L("A lista de campos que a API promete. Campo fora dela é recusado, mesmo que exista no banco.", "The list of fields the API promises. A field outside it is rejected, even if it exists in the database.")),
   termo(L("Resposta parcial", "Partial response"), L("`data` com os campos que deram certo e `errors` com o `path` de cada campo que falhou.", "`data` with the fields that worked and `errors` with the `path` of each field that failed."))],
  [oficina(L("Escreva o resolvedor do quadro. Devolva em `data.pedidos` só os campos pedidos, na ordem pedida, respeitando `primeiros` (padrão 10). Quando vier `{\"colonia\": {\"campos\": [...]}}`, busque as colônias de todos os pedidos numa chamada só a `buscarColonias`, sem ids repetidos, e não busque colônia nenhuma se ela não foi pedida. Colônia que não existe vira `null`, com uma entrada em `errors` (`path` até o campo, `extensions.code` = `NAO_ENCONTRADO`); sem erros, a resposta não leva `errors`.",
       "Write the board's resolver. Return in `data.pedidos` only the requested fields, in the requested order, honouring `primeiros` (default 10). When `{\"colonia\": {\"campos\": [...]}}` is present, fetch the colonies for every order in a single call to `buscarColonias`, with no repeated ids, and don't fetch any colony if it wasn't requested. A colony that doesn't exist becomes `null`, with an entry in `errors` (`path` down to the field, `extensions.code` = `NAO_ENCONTRADO`); with no errors, the response carries no `errors`."),
     _LOTE10_INI,
     [{"nome": L("Só os campos pedidos, e nenhuma colônia buscada à toa", "Only the requested fields, and no colony fetched for nothing"), "dados": _dados10(),
       "passos": [passo(_consulta10(["id", "qtd"], 3), {"status": 200, "campos": {"data.pedidos.length": 3, "data.pedidos.0": {"id": "4512", "qtd": 12}}, "naoTem": ["errors"], "dados": {"consultas": 1}})]},
      {"nome": L("5 pedidos de 3 colônias: 2 consultas, 3 chaves", "5 orders from 3 colonies: 2 queries, 3 keys"), "dados": _dados10(),
       "passos": [passo(_consulta10(["id", {"colonia": {"campos": ["nome"]}}], 5), {"status": 200, "campos": {"data.pedidos.4": {"id": "4516", "colonia": {"nome": "Estação Brejo"}}}, "naoTem": ["errors"], "dados": {"consultas": 2, "chavesBuscadas": 3}})]},
      {"nome": L("Colônia que sumiu: o resto da lista continua", "A missing colony: the rest of the list carries on"),
       "dados": _dados10(pedidos=[dict(_PEDIDOS10[0]), {"id": "4520", "item": "folha", "qtd": 7, "colonia_id": "sauva-sul", "nota_interna": ""}, dict(_PEDIDOS10[2])]),
       "passos": [passo(_consulta10(["id", {"colonia": {"campos": ["nome", "regiao"]}}], 3), {"status": 200, "campos": {"data.pedidos.1.colonia": None, "data.pedidos.2.colonia": {"nome": "Colônia Boreal", "regiao": "norte"}, "errors.length": 1, "errors.0.path": ["pedidos", 1, "colonia"], "errors.0.extensions.code": "NAO_ENCONTRADO"}, "dados": {"consultas": 2}})]}],
     _LOTE10_SOL,
     L("Projetar campo a campo fecha o vazamento: o que não foi pedido não sai, e `nota_interna` some da resposta. O lote vem de juntar `colonia_id` de todos os pedidos num `Set` e chamar `buscarColonias` uma vez: 5 pedidos de 3 colônias viram 2 consultas e 3 chaves, e 50 pedidos de 7 colônias também viram 2. A colônia ausente vira `null` com `path: [\"pedidos\", 1, \"colonia\"]`, e os outros pedidos chegam inteiros: é a resposta parcial que a tela sabe desenhar.",
       "Projecting field by field closes the leak: what wasn't requested doesn't go out, and `nota_interna` disappears from the response. The batch comes from gathering every order's `colonia_id` into a `Set` and calling `buscarColonias` once: 5 orders from 3 colonies become 2 queries and 3 keys, and 50 orders from 7 colonies also become 2. The missing colony becomes `null` with `path: [\"pedidos\", 1, \"colonia\"]`, and the other orders arrive whole: it's the partial response the screen knows how to draw."),
     [L("Quantas vezes `buscarColonias` deve rodar por requisição, seja qual for o tamanho da lista?", "How many times should `buscarColonias` run per request, whatever the list's size?"),
      L("`const ids = [...new Set(lista.map((p) => p.colonia_id))]` e uma chamada só; depois, para cada pedido, `colonias[p.colonia_id]` ou `null` com um erro.", "`const ids = [...new Set(lista.map((p) => p.colonia_id))]` and a single call; then, for each order, `colonias[p.colonia_id]` or `null` with an error.")]),
   numero(L("O portão vai calcular o custo antes de executar: cada objeto que pode voltar conta 1, e uma lista sem `primeiros` conta 50. Qual é o custo desta consulta (o limite será 200)?", "The gate will work out the cost before executing: every object that may come back counts 1, and a list without `primeiros` counts 50. What is this query's cost (the limit will be 200)?"),
     210, L("Cada pedido custa 1 (ele) + 1 (a colônia) + 5 (os pedidos da colônia) = 7. São até 30 pedidos: 30 × 7 = **210**, acima de 200, e a consulta é recusada sem tocar no jardim. Repare que o custo nasce da multiplicação pelos tamanhos das listas, e não do número de campos escalares, que não acrescentam objetos.", "Each order costs 1 (itself) + 1 (the colony) + 5 (the colony's orders) = 7. There are up to 30 orders: 30 × 7 = **210**, above 200, and the query is rejected without touching the garden. Notice the cost comes from multiplying by the list sizes, not from the number of scalar fields, which add no objects."),
     [L("Calcule o custo de UM pedido e multiplique pelo tamanho da lista de cima.", "Work out the cost of ONE order and multiply by the size of the list above it."),
      L("Um pedido: 1 + colônia (1) + 5 pedidos da colônia. Depois, vezes 30.", "One order: 1 + colony (1) + the colony's 5 orders. Then times 30.")],
     contexto=troca(L("Corpo recebido", "Incoming body"), '{"pedidos": {"primeiros": 30, "campos": [\n  "id",\n  {"colonia": {"campos": [\n    "nome",\n    {"pedidos": {"primeiros": 5, "campos": ["id", "qtd"]}}\n  ]}}\n]}}'),
     tolerancia=0.5, dica_erro=L("Os campos escalares (id, nome, qtd) não contam; só os objetos: pedido, colônia e os 5 pedidos dela.", "Scalar fields (id, nome, qtd) don't count; only objects: the order, the colony and its 5 orders.")),
   escolha(L("O Tico propõe outra proteção: “executa normalmente e, se `ctx.dados.consultas` passar de 50, interrompe e devolve erro”. O que você responde?", "Tico proposes a different guard: “run it as usual and, if `ctx.dados.consultas` goes over 50, stop and return an error”. What do you reply?"),
     [(L("Funciona, desde que o corte seja em 10 consultas", "It works, as long as the cut-off is 10 queries"), False, L("Com lote, uma consulta abusiva faz poucas consultas, mas cada uma traz milhares de linhas: o contador nem dispara.", "With batching, an abusive query makes few queries, but each brings back thousands of rows: the counter never fires.")),
      (L("O dano já aconteceu quando o contador dispara", "The damage is done when the counter fires"), True, L("Isso: a estrutura já diz quanto a consulta vai custar. Calcular antes é barato e recusa sem tocar no jardim.", "Right: the structure already tells you what the query will cost. Working it out first is cheap and rejects without touching the garden.")),
      (L("Melhor ainda: um timeout de 5 s por consulta", "Better still: a 5 s timeout per query"), False, L("O timeout corta depois de 5 s de CPU e jardim ocupados, e repetido por um robô derruba o portão do mesmo jeito.", "The timeout cuts in after 5 s of busy CPU and garden, and repeated by a bot it brings the gate down just the same."))],
     L("Contar durante a execução mede o estrago; não evita. A consulta é um dado que chega antes de qualquer trabalho: dá para medir profundidade e custo só percorrendo o JSON, recusar com 400 e deixar o jardim intocado. Timeout continua útil como última rede, não como limite principal.", "Counting during execution measures the damage; it doesn't prevent it. The query is data that arrives before any work: you can measure depth and cost just by walking the JSON, reject with a 400 and leave the garden untouched. A timeout is still useful as a last safety net, not as the main limit."),
     [L("Em que momento o portão já sabe tudo o que precisa para recusar?", "At what point does the gate already know everything it needs to reject?"), L("A estrutura do corpo chega antes da primeira consulta.", "The body's structure arrives before the first query.")]),
   oficina(L("O executor já funciona (um lote por nível), mas confia em tudo o que recebe. Escreva a validação que roda **antes** dele. Recuse com 400 e `{errors: [{message, extensions: {code}}]}`, sem `data` e sem nenhuma consulta: corpo inválido (`CORPO_INVALIDO`); campo que não está no `ESQUEMA`, inclusive escalar usado como relação ou o contrário (`CAMPO_DESCONHECIDO`); mais de 3 níveis de objeto, contando a lista de pedidos como 1 (`PROFUNDIDADE_EXCEDIDA`); custo acima de 200, com a mesma conta do exercício anterior (`CUSTO_EXCEDIDO`). Confira a profundidade antes do custo.",
       "The executor already works (one batch per level), but it trusts whatever it gets. Write the validation that runs **before** it. Reject with 400 and `{errors: [{message, extensions: {code}}]}`, with no `data` and no queries at all: invalid body (`CORPO_INVALIDO`); a field not in `ESQUEMA`, including a scalar used as a relation or the other way round (`CAMPO_DESCONHECIDO`); more than 3 object levels, counting the order list as 1 (`PROFUNDIDADE_EXCEDIDA`); cost above 200, using the previous exercise's calculation (`CUSTO_EXCEDIDO`). Check depth before cost."),
     _LIMITES10_INI,
     [{"nome": L("A consulta do quadro passa (custo 40)", "The board's query passes (cost 40)"), "dados": _dados10(),
       "passos": [passo(_consulta10(["id", {"colonia": {"campos": ["nome"]}}], 20), {"status": 200, "campos": {"data.pedidos.length": 5, "data.pedidos.3.colonia.nome": "Colônia Cupim"}, "dados": {"consultas": 2}})]},
      {"nome": L("Campo fora do esquema não vaza; corpo quebrado não vira 500", "A field outside the schema doesn't leak; a broken body doesn't become a 500"), "dados": _dados10(),
       "passos": [passo(_consulta10(["id", "nota_interna"], 5), {"status": 400, "campos": {"errors.0.extensions.code": "CAMPO_DESCONHECIDO"}, "naoTem": ["data"], "dados": {"consultas": 0}}),
                  passo({"metodo": "POST", "rota": "/consulta", "cabecalhos": {"Content-Type": "application/json"}, "corpo": '{"pedidos": {"campos": ['}, {"status": 400, "campos": {"errors.0.extensions.code": "CORPO_INVALIDO"}, "dados": {"consultas": 0}})]},
      {"nome": L("30 níveis: recusada antes de tocar no jardim", "30 levels: rejected before touching the garden"), "dados": _dados10(),
       "passos": [passo(_consulta10(_fundo10(30), 2), {"status": 400, "campos": {"errors.0.extensions.code": "PROFUNDIDADE_EXCEDIDA"}, "naoTem": ["data"], "dados": {"consultas": 0}})]},
      {"nome": L("Lista sem primeiros conta 50 (custo 250)", "A list without primeiros counts 50 (cost 250)"), "dados": _dados10(),
       "passos": [passo(_consulta10(["id", {"colonia": {"campos": [{"pedidos": {"primeiros": 3, "campos": ["id"]}}]}}]), {"status": 400, "campos": {"errors.0.extensions.code": "CUSTO_EXCEDIDO"}, "dados": {"consultas": 0}})]},
      {"nome": L("Custo 200 passa; 202 não", "Cost 200 passes; 202 doesn't"), "dados": _dados10(),
       "passos": [passo(_consulta10(["id", {"colonia": {"campos": ["nome"]}}], 100), {"status": 200, "dados": {"consultas": 2}}),
                  passo(_consulta10(["id", {"colonia": {"campos": ["nome"]}}], 101), {"status": 400, "campos": {"errors.0.extensions.code": "CUSTO_EXCEDIDO"}, "dados": {"consultas": 2}})]}],
     _LIMITES10_SOL,
     L("Uma função recursiva `medir(tipo, campos)` resolve tudo numa passada: para cada campo, confere no `ESQUEMA` se ele existe com aquele formato, soma o custo dos filhos (vezes `primeiros`, ou 50 se a lista não disser) e guarda a maior profundidade. Só se a medida couber nos limites o executor é chamado. Os erros comuns caem nos testes: usar 10 como padrão quando falta `primeiros` (aí a consulta de custo 250 passa), contar só a lista de cima, ou validar depois de executar, quando `consultas` já não é 0. E o `nota_interna` mostra por que o esquema é uma lista permitida: o executor devolveria qualquer coluna que existisse no registro.",
       "A recursive `medir(tipo, campos)` function handles everything in one pass: for each field, it checks in `ESQUEMA` that it exists in that form, adds the children's cost (times `primeiros`, or 50 if the list doesn't say) and keeps the greatest depth. The executor is only called if the measurement fits the limits. The common mistakes fall into the tests: using 10 as the default when `primeiros` is missing (then the cost-250 query passes), counting only the top list, or validating after executing, when `consultas` is no longer 0. And `nota_interna` shows why the schema is an allow-list: the executor would hand back any column that existed in the row."),
     [L("Dá para escrever uma função que devolve `{custo, profundidade}` de UM registro e chama a si mesma para cada relação?", "Can you write a function that returns `{custo, profundidade}` for ONE record and calls itself for each relation?"),
      L("Para cada relação: `const filho = medir(rel.tipo, sub.campos); custo += (rel.lista ? sub.primeiros ?? 50 : 1) * filho.custo; profundidade = Math.max(profundidade, 1 + filho.profundidade);`. No fim, custo total = `(primeiros ?? 50) * medida.custo`.", "For each relation: `const filho = medir(rel.tipo, sub.campos); custo += (rel.lista ? sub.primeiros ?? 50 : 1) * filho.custo; profundidade = Math.max(profundidade, 1 + filho.profundidade);`. At the end, total cost = `(primeiros ?? 50) * medida.custo`.")])],
  oficina(L("Caso novo: o quadro da rota norte agora exige `Authorization: Bearer <token>`, e `ctx.dados.tokens[token]` diz qual colônia chama. Todas as colônias da rota veem os pedidos da rota, mas `colonia.contato` só aparece para a própria colônia. Sem token válido, 401 com `WWW-Authenticate` e nenhuma consulta. Contato de outra colônia vira `null`, com um erro por ocorrência (`path` até `contato`, `code` = `FORBIDDEN`), e o resto dos dados continua na resposta 200.",
     "New case: the northern route's board now requires `Authorization: Bearer <token>`, and `ctx.dados.tokens[token]` says which colony is calling. Every colony on the route sees the route's orders, but `colonia.contato` only appears to the colony itself. Without a valid token, 401 with `WWW-Authenticate` and no queries. Another colony's contact becomes `null`, with one error per occurrence (`path` down to `contato`, `code` = `FORBIDDEN`), and the rest of the data stays in the 200 response."),
   _AUTZ10_INI,
   [{"nome": L("Sem token: 401 e nada consultado", "No token: 401 and nothing queried"), "dados": _dados10(tokens={"tk-boreal": "boreal", "tk-brejo": "brejo"}),
     "passos": [passo(_com_token10(None, ["id"], 3), {"status": 401, "cabecalhos": {"WWW-Authenticate": True}, "dados": {"consultas": 0}})]},
    {"nome": L("Contato só da própria colônia; nome e pedidos ficam", "Contact only for the colony itself; names and orders stay"), "dados": _dados10(tokens={"tk-boreal": "boreal", "tk-brejo": "brejo"}),
     "passos": [passo(_com_token10("tk-boreal", ["id", {"colonia": {"campos": ["nome", "contato"]}}], 4),
                      {"status": 200, "campos": {"data.pedidos.0.colonia": {"nome": "Colônia Boreal", "contato": "compras@boreal.col"}, "data.pedidos.1.colonia": {"nome": "Estação Brejo", "contato": None},
                                                  "errors.length": 2, "errors.0.path": ["pedidos", 1, "colonia", "contato"], "errors.1.path": ["pedidos", 3, "colonia", "contato"], "errors.0.extensions.code": "FORBIDDEN"}})]},
    {"nome": L("Sem pedir contato, sem errors", "Not asking for contact, no errors"), "dados": _dados10(tokens={"tk-boreal": "boreal", "tk-brejo": "brejo"}),
     "passos": [passo(_com_token10("tk-brejo", ["id", {"colonia": {"campos": ["nome"]}}], 3), {"status": 200, "campos": {"data.pedidos.0.colonia": {"nome": "Colônia Boreal"}}, "naoTem": ["errors"], "dados": {"consultas": 2}})]},
    {"nome": L("Token desconhecido também é 401", "An unknown token is also a 401"), "dados": _dados10(tokens={"tk-boreal": "boreal", "tk-brejo": "brejo"}),
     "passos": [passo(_com_token10("tk-falso", ["id"], 3), {"status": 401, "dados": {"consultas": 0}})]}],
   _AUTZ10_SOL,
   L("Autenticação é da requisição inteira: sem token válido, 401 antes de qualquer consulta. Autorização aqui é **por campo e por objeto**: o mesmo token pode ler `contato` do pedido 4512 (Boreal) e não do 4513 (Brejo). Recusar a requisição inteira com 403 quebraria o quadro, que é legítimo; esconder o campo sem avisar deixaria o app sem saber se o contato está vazio ou proibido. O `null` com `FORBIDDEN` no `path` exato diz as duas coisas (OWASP API3:2023, autorização por propriedade).",
     "Authentication covers the whole request: without a valid token, 401 before any query. Authorisation here is **per field and per object**: the same token may read `contato` on order 4512 (Boreal) and not on 4513 (Brejo). Rejecting the whole request with 403 would break the board, which is legitimate; hiding the field silently would leave the app unable to tell whether the contact is empty or forbidden. A `null` with `FORBIDDEN` at the exact `path` says both (OWASP API3:2023, property-level authorisation)."),
   [L("A decisão de mostrar o contato depende de quem chama e de qual colônia é dona daquele pedido. Onde, no código, você tem as duas coisas ao mesmo tempo?", "The decision to show the contact depends on who's calling and which colony owns that order. Where in the code do you have both at once?"),
    L("Dentro do `map`, depois de projetar: `if (\"contato\" in visivel && c.id !== quem) { visivel.contato = null; errors.push({ path: [\"pedidos\", i, \"colonia\", \"contato\"], extensions: { code: \"FORBIDDEN\" } }); }`.", "Inside the `map`, after projecting: `if (\"contato\" in visivel && c.id !== quem) { visivel.contato = null; errors.push({ path: [\"pedidos\", i, \"colonia\", \"contato\"], extensions: { code: \"FORBIDDEN\" } }); }`.")]),
  L("Junte as chaves **por nível**, valide a estrutura **antes** de executar e deixe cada campo falhar **sozinho**, com `null` e `path`.", "Gather keys **per level**, validate the structure **before** executing and let each field fail **on its own**, with `null` and a `path`."),
  [escolha(L("Uma consulta pede um campo que não está no esquema público, mas existe no registro do banco. O que o portão faz?", "A query asks for a field that isn't in the public schema but exists in the database row. What does the gate do?"),
     [(L("Devolve o campo, já que o dado existe", "Returns the field, since the data exists"), False, L("É o vazamento do `nota_interna`: o banco tem mais do que a API promete.", "That's the `nota_interna` leak: the database holds more than the API promises.")),
      (L("Recusa com 400 antes de executar", "Rejects with 400 before executing"), True, L("Isso: o esquema é uma lista permitida, e a recusa não toca no jardim.", "Right: the schema is an allow-list, and the rejection doesn't touch the garden.")),
      (L("Devolve o campo como null, sem erro", "Returns the field as null, with no error"), False, L("Esconde um erro do cliente e ainda executa a consulta.", "It hides a client error and still runs the query."))],
     L("Esquema público é lista permitida; o resto é 400 antes de executar.", "The public schema is an allow-list; anything else is a 400 before executing."), [L("Quem decide o que a API expõe: o banco ou o esquema?", "Who decides what the API exposes: the database or the schema?"), L("Erro de pedido vem antes da execução.", "A request error comes before execution.")])],
  resumo=L("O resolvedor escrito à mão faz N+1, devolve campos fora do esquema e aceita consultas sem limite de profundidade e custo.", "The hand-written resolver does N+1, returns fields outside the schema and accepts queries with no depth or cost limit."),
  oficina=True))

# ======================= Mundo 11 · Resilience =======================
M.append(missao("m11a", 11, L("A noite em que o estoque ficou lento", "The night inventory went slow"), "ruth",
  L("Sexta, 21h12. O serviço de estoque passou a responder em 25 s, em vez dos 80 ms de sempre. Em 4 minutos, o portão parou de responder até em `/catalogo` e `/status`, que nem usam o estoque. O log de pedidos dizia “pool de conexões esgotado”, e o estoque recebeu 27 vezes o tráfego normal. A Dona Ruth fecha o caderno: “Serviço morto a gente percebe na hora. Serviço lento leva todo mundo junto.”",
    "Friday, 21:12. The inventory service started answering in 25 s instead of its usual 80 ms. Within 4 minutes, the gate stopped answering even `/catalogo` and `/status`, which don't touch inventory. The orders log said “connection pool exhausted”, and inventory got 27 times its normal traffic. Ruth shuts her notebook: “A dead service you notice right away. A slow one takes everyone down with it.”"),
  L("Toda chamada de rede precisa de **timeout**, no cliente (quanto espero) e no servidor (quanto trabalho antes de desistir). Numa cadeia, o certo é um **orçamento de tempo** (deadline) que desce com o pedido: cada salto usa o que sobrou, e ninguém continua trabalhando depois que o chamador desistiu. **Novas tentativas** em várias camadas se multiplicam: tente em um lugar só, com backoff e jitter, só para falhas transitórias e operações idempotentes. O **circuit breaker** para de chamar quem está falhando (fechado, aberto, meio-aberto), e o **bulkhead** separa recursos por dependência para que uma lentidão não afogue o resto. Pela lei de Little, conexões ocupadas = taxa × tempo de espera: timeout alto demais esgota o pool.",
    "Every network call needs a **timeout**, on the client (how long I wait) and on the server (how long I work before giving up). Along a chain, the right thing is a **time budget** (deadline) that travels down with the request: each hop uses what's left, and nobody keeps working after the caller has given up. **Retries** across several layers multiply: retry in one place only, with backoff and jitter, only for transient failures and idempotent operations. A **circuit breaker** stops calling whatever is failing (closed, open, half-open), and a **bulkhead** splits resources per dependency so one slowdown doesn't drown the rest. By Little's law, busy connections = rate × waiting time: a timeout that's too long drains the pool."),
  [termo(L("Deadline", "Deadline"), L("O prazo total do pedido, que cada serviço da cadeia recebe e respeita.", "The request's total time limit, which each service in the chain receives and honours.")),
   termo(L("Circuit breaker", "Circuit breaker"), L("Disjuntor que para de chamar uma dependência que está falhando e testa de vez em quando se ela voltou.", "A switch that stops calling a failing dependency and checks now and then whether it's back.")),
   termo(L("Bulkhead", "Bulkhead"), L("Compartimentos separados (pools, filas) por dependência, para uma falha não inundar as outras.", "Separate compartments (pools, queues) per dependency, so one failure doesn't flood the others.")),
   termo(L("Tempestade de retries", "Retry storm"), L("Novas tentativas em várias camadas que multiplicam a carga sobre quem já está mal.", "Retries in several layers that multiply the load on whoever is already struggling."))],
  [numero(L("O portão chama pedidos, pedidos chama reservas e reservas chama o estoque. Cada camada faz até 3 tentativas (1 original + 2 novas). Com o estoque falhando sempre, quantas chamadas um único pedido do usuário gera no estoque?", "The gate calls orders, orders calls reservations and reservations calls inventory. Each layer makes up to 3 attempts (1 original + 2 retries). With inventory always failing, how many calls does a single user request generate at inventory?"),
     27, L("Cada tentativa do portão gera 3 em pedidos, e cada uma dessas gera 3 em reservas, e cada uma de reservas chama o estoque 3 vezes: 3 × 3 × 3 = **27**. Exatamente o “27 vezes o tráfego” do log. Por isso a nova tentativa fica em **uma** camada só.", "Each gate attempt produces 3 at orders, each of those produces 3 at reservations, and each reservation attempt calls inventory 3 times: 3 × 3 × 3 = **27**. Exactly the log's “27 times the traffic”. That's why retries live in **one** layer only."),
     [L("As tentativas se somam ou se multiplicam de uma camada para a outra?", "Do the attempts add up or multiply from one layer to the next?"), L("Três camadas, três tentativas em cada: 3 elevado a quanto?", "Three layers, three attempts each: 3 to the power of what?")],
     tolerancia=0.1, dica_erro=L("Não é 3 + 3 + 3: cada tentativa de cima dispara todas as de baixo.", "It's not 3 + 3 + 3: each attempt above fires all the ones below.")),
   numero(L("Pedidos recebe 50 requisições/s que chamam o estoque, com um pool de 200 conexões e timeout de 30 s. O estoque para de responder. Em quantos segundos o pool esgota?", "Orders gets 50 requests/s that call inventory, with a pool of 200 connections and a 30 s timeout. Inventory stops answering. In how many seconds is the pool exhausted?"),
     4, L("Ninguém devolve conexão antes de 30 s, e chegam 50 por segundo: 200 ÷ 50 = **4 s**. Para sustentar 30 s, seriam 50 × 30 = 1.500 conexões (lei de Little). Com timeout de 2 s, bastam 50 × 2 = 100, e o pool de 200 aguenta.", "Nobody returns a connection before 30 s, and 50 arrive every second: 200 ÷ 50 = **4 s**. To hold 30 s, you'd need 50 × 30 = 1,500 connections (Little's law). With a 2 s timeout, 50 × 2 = 100 is enough, and the pool of 200 holds."),
     [L("Quantas conexões ficam presas a cada segundo, e quando a primeira é devolvida?", "How many connections get stuck every second, and when is the first one returned?"), L("Pool dividido pela taxa de chegada.", "Pool divided by arrival rate.")],
     tolerancia=0.05, dica_erro=L("O timeout de 30 s só diz que nenhuma conexão volta antes disso; a conta é pool ÷ taxa.", "The 30 s timeout only says no connection comes back before then; the sum is pool ÷ rate.")),
   numero(L("O portão recebe o pedido com orçamento de 1.500 ms. Gasta 100 ms e repassa o prazo. Pedidos gasta 350 ms validando antes de chamar o estoque. Quantos milissegundos de prazo pedidos deve passar ao estoque?", "The gate receives the request with a 1,500 ms budget. It spends 100 ms and passes the deadline on. Orders spends 350 ms validating before calling inventory. How many milliseconds of deadline should orders pass to inventory?"),
     1050, L("1.500 − 100 − 350 = **1.050 ms**. Se cada serviço usasse um timeout fixo próprio (por exemplo, 2 s), o estoque continuaria trabalhando depois que o portão já tivesse respondido 504 ao usuário. O gRPC faz isso nativamente com deadlines; em HTTP, a equipe propaga o prazo num cabeçalho próprio.", "1,500 − 100 − 350 = **1,050 ms**. If each service used its own fixed timeout (say, 2 s), inventory would keep working after the gate had already answered 504 to the user. gRPC does this natively with deadlines; over HTTP, the team propagates the deadline in its own header."),
     [L("O orçamento é do pedido inteiro, não de cada serviço.", "The budget belongs to the whole request, not to each service."), L("Subtraia o que já foi gasto antes da chamada.", "Subtract what was already spent before the call.")],
     unidade="ms", tolerancia=0.01, dica_erro=L("Desconte os dois trechos já gastos: o do portão e o de pedidos.", "Take off both stretches already spent: the gate's and orders'.")),
   ordenar(L("Ponha em ordem o ciclo do circuit breaker do estoque durante o incidente.", "Put the inventory circuit breaker's cycle during the incident in order."),
     [L("Fechado: as chamadas passam e as falhas são contadas", "Closed: calls go through and failures are counted"),
      L("Mais de 50% de falha nas últimas 20 chamadas: abre", "Over 50% failures in the last 20 calls: it opens"),
      L("Aberto: responde na hora com erro ou fallback, sem chamar o estoque, por 30 s", "Open: answers at once with an error or fallback, without calling inventory, for 30 s"),
      L("Meio-aberto: deixa passar poucas chamadas de teste", "Half-open: lets a few test calls through"),
      L("As chamadas de teste dão certo: fecha de novo", "The test calls succeed: it closes again")],
     L("Fechado conta falhas; ao passar do limite, **abre** e falha rápido, o que protege quem chama e dá ar a quem está mal. Depois do tempo de espera, **meio-aberto** testa com poucas chamadas: se derem certo, fecha; se falharem, volta a abrir.", "Closed counts failures; past the threshold, it **opens** and fails fast, which protects the caller and gives the struggling service room to breathe. After the cool-down, **half-open** tests with a few calls: if they succeed, it closes; if they fail, it opens again."),
     [L("Em qual estado nenhuma chamada chega ao estoque?", "In which state does no call reach inventory?"), L("O meio-aberto é o teste antes de fechar.", "Half-open is the test before closing.")]),
   classificar(L("O cliente de pedidos recebeu estas falhas do estoque. Em quais vale uma nova tentativa automática?", "The orders client got these failures from inventory. Which ones deserve an automatic retry?"),
     [("sim", L("Repetir (com backoff)", "Retry (with backoff)")), ("nao", L("Não repetir", "Don't retry"))],
     [(L("503 com Retry-After: 2", "503 with Retry-After: 2"), "sim"),
      (L("429 com Retry-After: 10", "429 with Retry-After: 10"), "sim"),
      (L("Conexão recusada antes de enviar o pedido", "Connection refused before sending the request"), "sim"),
      (L("Timeout num GET /estoque/semente-12", "Timeout on GET /estoque/semente-12"), "sim"),
      (L("Timeout num POST /reservas sem Idempotency-Key", "Timeout on POST /reservas with no Idempotency-Key"), "nao"),
      (L("422: quantidade negativa", "422: negative quantity"), "nao"),
      (L("403: escopo estoque:escrever ausente", "403: missing estoque:escrever scope"), "nao")],
     L("Repete-se o que é **transitório** e **seguro**: 503 e 429 (respeitando Retry-After), conexão que nem chegou a enviar, timeout de operação idempotente. Timeout de POST sem chave é perigoso: o estoque pode ter reservado, e repetir reserva duas vezes. Erros 4xx de validação e permissão vão falhar igual na próxima vez.", "You retry what is **transient** and **safe**: 503 and 429 (honouring Retry-After), a connection that never got to send, a timeout on an idempotent operation. A timeout on a POST without a key is dangerous: inventory may have reserved, and retrying reserves twice. 4xx validation and permission errors will fail the same way next time."),
     [L("A próxima tentativa tem chance de dar outro resultado? E pode causar efeito em dobro?", "Could the next attempt give a different result? And could it cause a double effect?"), L("Timeout de POST sem chave: você não sabe se a reserva aconteceu.", "Timeout on a POST without a key: you don't know whether the reservation happened.")]),
   escolha(L("O portão usa um pool só de 200 conexões para estoque, pagamentos e catálogo. O estoque ficou lento e o catálogo caiu junto. O que resolve sem criar outro problema?", "The gate uses a single pool of 200 connections for inventory, payments and catalogue. Inventory went slow and the catalogue fell with it. What fixes it without creating another problem?"),
     [(L("Aumentar o pool para 2.000 conexões", "Raise the pool to 2,000 connections"), False, L("Só adia o esgotamento, gasta memória e manda ainda mais carga para o estoque, que já está mal.", "It only delays exhaustion, burns memory and sends even more load to inventory, which is already struggling.")),
      (L("Tirar o timeout do catálogo para ele não falhar", "Remove the catalogue's timeout so it doesn't fail"), False, L("O catálogo não falhava por timeout próprio: faltava conexão livre no pool compartilhado.", "The catalogue wasn't failing on its own timeout: there was no free connection left in the shared pool.")),
      (L("Um pool por dependência, com limite próprio", "One pool per dependency, each with its own limit"), True, L("Isso: bulkhead. O estoque lento esgota só o compartimento dele; catálogo e pagamentos seguem.", "Yes: a bulkhead. Slow inventory drains only its own compartment; catalogue and payments carry on."))],
     L("**Bulkhead** é o compartimento estanque do navio: pools, filas ou limites de concorrência separados por dependência. A lentidão de uma enche só o seu compartimento.", "A **bulkhead** is the ship's watertight compartment: separate pools, queues or concurrency limits per dependency. One dependency's slowness fills only its own compartment."),
     [L("Por que o catálogo caiu se ele nem chama o estoque?", "Why did the catalogue fall if it doesn't even call inventory?"), L("O recurso compartilhado é o pool.", "The shared resource is the pool.")]),
   bancada(L("Reconfigure a chamada de pedidos ao estoque para passar no dia normal, no soluço de 1 s e na noite de sexta.", "Reconfigure the orders-to-inventory call so it passes on a normal day, during a 1 s blip and on Friday night."),
     [("timeout", L("Timeout pedidos → estoque", "Orders → inventory timeout"), [("30s", L("30 s", "30 s")), ("2s", L("2 s (p99 normal do estoque: 400 ms)", "2 s (inventory's normal p99: 400 ms)")), ("200ms", L("200 ms", "200 ms"))]),
      ("retry", L("Novas tentativas", "Retries"), [("todas", L("3 tentativas em cada camada", "3 attempts in every layer")), ("borda", L("só no portão: 1 nova tentativa, backoff com jitter", "gate only: 1 retry, backoff with jitter")), ("nenhuma", L("nenhuma", "none"))]),
      ("disjuntor", L("Circuit breaker no estoque", "Circuit breaker on inventory"), [("off", L("desligado", "off")), ("on", L("abre com 50% de falha; meio-aberto após 30 s", "opens at 50% failures; half-open after 30 s"))])],
     {"timeout": "30s", "retry": "todas", "disjuntor": "off"},
     [teste(L("Dia normal (p99 do estoque: 400 ms)", "Normal day (inventory p99: 400 ms)"), "POST /pedidos  · 50 req/s\nestoque responde entre 60 e 400 ms",
        [caso({"timeout": "200ms"}, "504 em 4% dos pedidos\nlog: reserva concluída no estoque 310 ms depois do timeout ← estoque e pedido divergem", False),
         caso({}, "201 Created · p99 de ponta a ponta: 460 ms", True)]),
      teste(L("Soluço de 1 s (um nó do estoque reiniciando)", "1 s blip (one inventory node restarting)"), "POST /pedidos\nIdempotency-Key: folha-9031\n21h05:12 · nó estoque-3 fora por 1 s",
        [caso({"retry": "nenhuma"}, "503 Service Unavailable para 1.200 usuários durante o soluço", False),
         caso({}, "201 Created · a nova tentativa caiu num nó saudável (mesma Idempotency-Key)", True)]),
      teste(L("Sexta 21h12: estoque responde em 25 s", "Friday 21:12: inventory answers in 25 s"), "POST /pedidos · 50 req/s\nGET /catalogo · 300 req/s",
        [caso({"timeout": "30s"}, "pool de 200 conexões esgotado em 4 s\nGET /catalogo → 503 também ← o portão inteiro parou", False),
         caso({"retry": "todas"}, "estoque recebe 27× o tráfego e não se recupera\nfila de 40 mil chamadas no estoque às 21h20", False),
         caso({"disjuntor": "off"}, "cada usuário espera ~4 s pelo 503 (2 s + nova tentativa)\nestoque segue martelado; volta só às 21h41", False),
         caso({}, "503 em 3 ms com Retry-After: 30 · GET /catalogo normal\n21h13: meio-aberto testa 5 chamadas; 21h19: fecha", True)])],
     {"timeout": "2s", "retry": "borda", "disjuntor": "on"},
     L("Timeout de 200 ms corta pedidos saudáveis (o p99 normal é 400 ms) e cria reservas que o pedido acha que falharam. 30 s prende conexões até esgotar o pool. 2 s fica acima do p99 com folga e abaixo do que o pool aguenta (50 × 2 = 100 conexões). Tentar em todas as camadas multiplica por 27; nenhuma nova tentativa entrega ao usuário um soluço de 1 s. E sem disjuntor, mesmo com bom timeout, todo pedido ainda bate no estoque doente.", "A 200 ms timeout cuts healthy requests (the normal p99 is 400 ms) and creates reservations that orders thinks failed. 30 s holds connections until the pool runs dry. 2 s sits comfortably above the p99 and below what the pool can take (50 × 2 = 100 connections). Retrying in every layer multiplies by 27; no retries at all hands a 1 s blip to the user. And without a breaker, even with a good timeout, every request still hits the sick inventory service."),
     [L("O timeout certo fica acima do p99 normal e abaixo do que o pool aguenta. Qual dos três é esse?", "The right timeout sits above the normal p99 and below what the pool can take. Which of the three is that?"), L("Timeout de 2 s, uma única camada repetindo, e o disjuntor ligado.", "A 2 s timeout, a single layer retrying, and the breaker on.")])],
  escolha(L("O provedor externo de pagamentos leva de 2 a 8 s (p99 de 6 s) para aprovar, e o orçamento do portão para POST /pedidos é 3 s. O Tico quer subir o orçamento para 10 s. O que você propõe?", "The external payment provider takes 2 to 8 s (p99 6 s) to approve, and the gate's budget for POST /pedidos is 3 s. Tico wants to raise the budget to 10 s. What do you propose?"),
     [(L("Aprovar de forma assíncrona: 202 e aviso depois", "Approve asynchronously: 202 and a notice later"), True, L("Isso: o pedido é aceito com status “aguardando pagamento”, a aprovação roda num worker e o cliente recebe webhook ou consulta o status.", "Yes: the order is accepted with status “awaiting payment”, approval runs in a worker and the client gets a webhook or polls the status.")),
      (L("Subir o orçamento do portão para 10 s", "Raise the gate's budget to 10 s"), False, L("Conexões presas por até 10 s em cada pedido: pela lei de Little, o pool precisa de cerca de 3,3 vezes mais conexões (10 s ÷ 3 s), e o usuário espera.", "Connections held for up to 10 s per request: by Little's law, the pool needs about 3.3 times as many connections (10 s ÷ 3 s), and the user waits.")),
      (L("Manter 3 s e repetir a chamada até a aprovação chegar", "Keep 3 s and retry the call until the approval arrives"), False, L("Cada nova tentativa reinicia uma cobrança lenta e arrisca cobrar duas vezes sem Idempotency-Key.", "Each retry restarts a slow charge and risks charging twice without an Idempotency-Key."))],
     L("Quando a dependência é legitimamente mais lenta que o orçamento, o problema não é o timeout: é fazer a espera **síncrona**. Tire a espera do caminho do pedido com 202, um worker e um aviso.", "When the dependency is legitimately slower than the budget, the problem isn't the timeout: it's making the wait **synchronous**. Take the wait off the request path with 202, a worker and a notice."),
     [L("O usuário precisa esperar a aprovação com a conexão aberta?", "Does the user need to wait for approval with the connection open?"), L("Lembre do mundo das filas: 202 Accepted.", "Remember the queues world: 202 Accepted.")]),
  L("Todo salto tem **prazo**, só **uma** camada repete, e quem está falhando **para de receber** chamadas.", "Every hop has a **deadline**, only **one** layer retries, and whatever is failing **stops getting** calls."),
  [escolha(L("Em qual estado o circuit breaker deixa passar só algumas chamadas de teste?", "In which state does the circuit breaker let only a few test calls through?"),
     [(L("Aberto, logo depois de disparar", "Open, right after tripping"), False, L("Aberto não deixa passar nada.", "Open lets nothing through.")),
      (L("Fechado, contando as falhas", "Closed, counting failures"), False, L("Fechado deixa passar tudo e conta falhas.", "Closed lets everything through and counts failures.")),
      (L("Meio-aberto", "Half-open"), True, L("Isso: é o teste antes de fechar.", "Right: it's the test before closing."))],
     L("Meio-aberto testa; fechado passa tudo; aberto barra tudo.", "Half-open tests; closed passes all; open blocks all."), [L("Qual estado é o teste?", "Which state is the test?"), L("Fica entre aberto e fechado.", "It sits between open and closed.")]),
   escolha(L("Três camadas, cada uma com 2 tentativas no total. Quantas chamadas chegam ao fundo se ele falhar sempre?", "Three layers, each with 2 attempts in total. How many calls reach the bottom if it always fails?"),
     [(L("6", "6"), False, L("Isso seria somar; as tentativas se multiplicam.", "That's adding; attempts multiply.")),
      (L("8", "8"), True, L("Isso: 2 × 2 × 2.", "Right: 2 × 2 × 2.")),
      (L("4", "4"), False, L("Faltou uma camada.", "One layer is missing."))],
     L("2³ = 8.", "2³ = 8."), [L("Some ou multiplique?", "Add or multiply?"), L("2 × 2 × 2.", "2 × 2 × 2.")])],
  resumo=L("O estoque ficou lento, o pool esgotou, as novas tentativas multiplicaram a carga e o portão inteiro parou.", "Inventory went slow, the pool ran dry, retries multiplied the load and the whole gate stopped.")))

M.append(missao("m11b", 11, L("Achar a agulha às 3 da manhã", "Finding the needle at 3 a.m."), "ada",
  L("Às 03h10, a Colônia Boreal reclama: “POST /pedidos às vezes leva 6 segundos.” O painel mostra latência média de 238 ms, tudo verde. Cada serviço gera o próprio id de requisição, e os logs são texto livre com o corpo inteiro do pedido, inclusive o cabeçalho Authorization. A Ada pede três coisas: achar o pedido lento, provar qual serviço atrasou, e garantir que a próxima regressão seja pega antes de ir para produção.",
    "At 03:10, Boreal Colony complains: “POST /pedidos sometimes takes 6 seconds.” The dashboard shows a mean latency of 238 ms, all green. Each service generates its own request id, and the logs are free text with the whole request body, Authorization header included. Ada asks for three things: find the slow request, prove which service caused the delay, and make sure the next regression gets caught before it reaches production."),
  L("Observabilidade é conseguir responder perguntas novas sem mudar o código. **Logs estruturados** (JSON com campos fixos, sem senha, token ou dado pessoal desnecessário), **métricas** pelo método **RED** (taxa, erros e duração por rota) e **traces**. O cabeçalho `traceparent` (W3C Trace Context) leva o mesmo trace-id por todos os saltos; cada serviço cria seu span e repassa o próprio id como pai. **Média engana**: uma cauda lenta some no meio de milhares de pedidos rápidos; use percentis (p95, p99) junto com a taxa de erro. Testes seguem a mesma lógica de custo: muitos de unidade para regras, de **contrato do consumidor** para a forma da API, alguns de integração com dependências reais e de carga para limites, cada um pegando um tipo de regressão.",
    "Observability means being able to answer new questions without changing the code. **Structured logs** (JSON with fixed fields, no passwords, tokens or unnecessary personal data), **metrics** using the **RED** method (rate, errors and duration per route) and **traces**. The `traceparent` header (W3C Trace Context) carries the same trace-id through every hop; each service creates its span and passes its own id on as the parent. **Averages lie**: a slow tail disappears among thousands of fast requests; use percentiles (p95, p99) alongside the error rate. Testing follows the same cost logic: many unit tests for rules, **consumer contract** tests for the API's shape, some integration tests with real dependencies and load tests for limits, each catching one kind of regression."),
  [termo(L("traceparent", "traceparent"), L("Cabeçalho W3C com versão, trace-id, id do span pai e flags: `00-<32 hex>-<16 hex>-01`.", "W3C header with version, trace-id, parent span id and flags: `00-<32 hex>-<16 hex>-01`.")),
   termo(L("RED", "RED"), L("Rate, Errors, Duration: as três métricas por rota que dizem se um serviço está bem.", "Rate, Errors, Duration: the three per-route metrics that tell you whether a service is healthy.")),
   termo(L("p99", "p99"), L("A latência abaixo da qual ficam 99% dos pedidos.", "The latency below which 99% of requests fall.")),
   termo(L("Teste de contrato do consumidor", "Consumer contract test"), L("O cliente registra o que usa da API; o provedor roda esses contratos antes de publicar.", "The client records what it uses from the API; the provider runs those contracts before releasing."))],
  [numero(L("Estas são 20 latências de POST /pedidos, já em ordem. A média dá 218,95 ms. Qual é o p95 pelo método do posto mais próximo (o valor na posição ⌈0,95 × 20⌉)?", "These are 20 POST /pedidos latencies, already sorted. The mean is 218.95 ms. What is the p95 by the nearest-rank method (the value at position ⌈0.95 × 20⌉)?"),
     1200, L("0,95 × 20 = 19: o p95 é o 19º valor, **1.200 ms**. A média (≈ 219 ms) não descreve nenhum pedido real: 17 ficaram abaixo de 71 ms e 3 passaram de 900 ms. A mediana (46,5 ms) mostra o típico; o p95 mostra a cauda, que é onde mora a reclamação da Boreal.", "0.95 × 20 = 19: the p95 is the 19th value, **1,200 ms**. The mean (≈ 219 ms) describes no real request: 17 came in under 71 ms and 3 went over 900 ms. The median (46.5 ms) shows the typical case; the p95 shows the tail, which is where Boreal's complaint lives."),
     [L("Em que posição da lista ordenada fica o p95?", "At what position in the sorted list is the p95?"), L("0,95 × 20 = 19. Conte até o 19º valor.", "0.95 × 20 = 19. Count to the 19th value.")],
     contexto=tabela([L("Posição", "Position"), L("Latências (ms)", "Latencies (ms)")],
       [["1–6", "30, 32, 35, 35, 38, 40"], ["7–12", "40, 42, 45, 45, 48, 50"], ["13–17", "52, 55, 60, 62, 70"], ["18–20", "900, 1200, 1500"]]),
     unidade="ms", tolerancia=0.05, dica_erro=L("O p95 não é a média nem o maior valor: é o 19º de 20.", "The p95 isn't the mean or the largest value: it's the 19th of 20.")),
   escolha(L("O acordo com os parceiros diz: “99% dos POST /pedidos em menos de 800 ms”. Qual métrica deve disparar o alerta?", "The partner agreement says: “99% of POST /pedidos under 800 ms”. Which metric should fire the alert?"),
     [(L("Latência média dos últimos 5 minutos", "Mean latency over the last 5 minutes"), False, L("2% dos pedidos em 6 s ainda dão média abaixo de 300 ms: o acordo quebra sem alerta.", "2% of requests at 6 s still give a mean under 300 ms: the agreement breaks with no alert.")),
      (L("p99 dos últimos 5 minutos acima de 800 ms", "p99 over the last 5 minutes above 800 ms"), True, L("Isso: mede exatamente o que foi prometido.", "Right: it measures exactly what was promised.")),
      (L("Qualquer pedido isolado acima de 2 segundos", "Any single request above 2 seconds"), False, L("Um pedido isolado lento acontece toda noite; o plantão acorda à toa e acaba silenciando o alerta.", "A single slow request happens every night; on-call wakes up for nothing and ends up muting the alert."))],
     L("Alerta bom mede a promessa. A promessa é sobre 99% dos pedidos, então o alerta olha o **p99**, numa janela que tenha pedidos suficientes. A média esconde a cauda; o máximo grita por qualquer caso isolado. Em produção madura, o alerta é pela queima do orçamento do SLO, em duas janelas (rápida e lenta): o acordo admite 1% acima de 800 ms, e o alerta dispara quando esse 1% está sendo gasto depressa demais.", "A good alert measures the promise. The promise is about 99% of requests, so the alert watches the **p99**, over a window with enough requests. The mean hides the tail; the maximum shouts about any isolated case. In mature production, alert on SLO error-budget burn, over two windows (fast and slow): the agreement allows 1% above 800 ms, and the alert fires when that 1% is being spent too fast."),
     [L("O que foi prometido, exatamente?", "What exactly was promised?"), L("“99% em menos de 800 ms” é a definição de um percentil.", "“99% under 800 ms” is the definition of a percentile.")]),
   escolha(L("Pedidos recebeu o cabeçalho abaixo e agora vai chamar o estoque. O que ele deve mandar?", "Orders received the header below and is now about to call inventory. What should it send?"),
     [(L("O mesmo traceparent, sem mudar nada", "The same traceparent, unchanged"), False, L("Aí o span do estoque aparece como filho do portão, e o trace perde o degrau de pedidos.", "Then inventory's span shows up as a child of the gate, and the trace loses the orders step.")),
      (L("Um traceparent novo em cada serviço, com outro trace-id", "A fresh traceparent in each service, with a different trace-id"), False, L("Quebra o trace em dois: ninguém consegue ligar a chamada do estoque ao pedido da Boreal.", "It splits the trace in two: nobody can link the inventory call to Boreal's request.")),
      (L("O mesmo trace-id, com o id do span de pedidos como pai", "The same trace-id, with orders' span id as the parent"), True, L("Isso: `00-4bf92f…4736-<id do span de pedidos>-01`. O trace continua e a árvore fica certa.", "Yes: `00-4bf92f…4736-<orders' span id>-01`. The trace continues and the tree is correct."))],
     L("O `traceparent` tem quatro partes: versão, **trace-id** (o mesmo do começo ao fim), **parent-id** (o span de quem está chamando agora) e flags (01 = amostrado). Cada salto mantém o trace-id e troca o parent-id pelo próprio span. As bibliotecas do OpenTelemetry fazem isso por você, se o cliente HTTP estiver instrumentado.", "`traceparent` has four parts: version, **trace-id** (the same from start to end), **parent-id** (the span of whoever is calling now) and flags (01 = sampled). Each hop keeps the trace-id and replaces the parent-id with its own span. OpenTelemetry libraries do this for you, if the HTTP client is instrumented."),
     [L("Qual parte identifica o pedido inteiro e qual identifica quem chamou?", "Which part identifies the whole request and which identifies who called?"), L("O segundo campo fica; o terceiro muda a cada salto.", "The second field stays; the third changes at every hop.")],
     contexto=troca(L("Cabeçalho recebido por pedidos", "Header received by orders"), "POST /pedidos\ntraceparent: 00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01")),
   escolha(L("Às 03h15, a Ada procura no coletor o trace do pedido #7718, de 6 s, e não acha nada. O log do portão mostra 290 pedidos acima de 5 s na última hora, mas o coletor só tem 3 traces assim. Por quê?", "At 03:15, Ada searches the collector for the trace of request #7718, which took 6 s, and finds nothing. The gate log shows 290 requests over 5 s in the last hour, but the collector only has 3 such traces. Why?"),
     [(L("O coletor guarda traces por pouco tempo, e o do pedido das 03h07 já tinha expirado antes da busca", "The collector keeps traces only briefly, and the one from 03:07 had already expired before the search"), False,
       L("A retenção é de 7 dias. E se fosse retenção, faltariam todos os traces antigos, não 287 de 290 lentos da mesma hora.", "Retention is 7 days. And if it were retention, every old trace would be missing, not 287 of 290 slow ones from the same hour.")),
      (L("O trace só é gravado quando o pedido termina com 5xx, e o de 6 s deu 201", "A trace is only stored when the request ends in a 5xx, and the 6 s one returned 201"), False,
       L("Não há regra assim na configuração; e os 3 traces lentos que existem também terminaram em 201.", "There's no such rule in the configuration; and the 3 slow traces that do exist also ended in 201.")),
      (L("A amostragem de 1% é decidida na entrada, antes de saber que o pedido seria lento", "The 1% sample is decided on entry, before anyone knows the request will be slow"), True,
       L("Isso: 1% de 290 dá uns 3. Amostragem de cauda decide no fim e guarda todos os lentos e com erro.", "Right: 1% of 290 is about 3. Tail-based sampling decides at the end and keeps every slow and failed one."))],
     L("Na **amostragem de cabeça**, o portão sorteia no começo se o trace vai ser gravado (a flag `01` do traceparent) e todos os saltos obedecem. É barata, mas cega: o pedido raro e lento tem 99% de chance de sumir. Na **amostragem de cauda**, os spans vão para um coletor que espera o trace terminar e então decide: guarda todos os lentos e com erro, e uma fração do resto. Custa memória no coletor e compensa exatamente na madrugada da reclamação.", "With **head sampling**, the gate draws at the start whether the trace will be stored (the traceparent's `01` flag) and every hop obeys. It's cheap but blind: the rare, slow request has a 99% chance of vanishing. With **tail sampling**, spans go to a collector that waits for the trace to finish and then decides: it keeps every slow and failed one, plus a fraction of the rest. It costs memory in the collector and pays off precisely on the night of the complaint."),
     [L("Quanto é 1% de 290?", "What's 1% of 290?"), L("Quando o portão decide gravar ou não, ele já sabe que o pedido vai demorar?", "When the gate decides whether to record, does it already know the request will be slow?")],
     contexto=troca(L("Configuração do coletor e buscas", "Collector configuration and searches"), "sampler: traceidratio 0.01   # decidido no portão, propagado na flag do traceparent\nretenção: 7 dias\n\n03:15 busca trace do pedido #7718 → 0 resultados\n03:15 busca duração > 5 s, última hora → 3 traces\n03:15 log do portão: 290 pedidos > 5 s na última hora")),
   escolha(L("Este é o trace do pedido lento da Boreal. Qual serviço causou o atraso?", "This is the trace of Boreal's slow request. Which service caused the delay?"),
     [(L("Pedidos, que ficou 6.080 ms aberto", "Orders, which stayed open for 6,080 ms"), False, L("Pedidos ficou aberto esperando os filhos; o tempo próprio dele é pequeno.", "Orders stayed open waiting on its children; its own time is small.")),
      (L("Pagamentos, pai do span mais longo", "Payments, parent of the longest span"), False, L("Pagamentos gasta 50 ms próprios; o resto é espera pela antifraude.", "Payments spends 50 ms of its own; the rest is waiting on anti-fraud.")),
      (L("Antifraude, com 5.850 ms de tempo próprio", "Anti-fraud, with 5,850 ms of its own time"), True, L("Isso: é a folha da árvore que concentra o tempo.", "Right: it's the leaf of the tree where the time piles up."))],
     L("Num trace, o span pai dura pelo menos o tempo dos filhos que ele espera. O que importa é o **tempo próprio**: duração do span menos a dos filhos. Siga o caminho mais longo até a folha: portão → pedidos → pagamentos → antifraude.", "In a trace, a parent span lasts at least as long as the children it waits on. What matters is **self time**: the span's duration minus its children's. Follow the longest path down to the leaf: gate → orders → payments → anti-fraud."),
     [L("Desconte de cada span o tempo dos filhos.", "Subtract each span's children's time from it."), L("Pagamentos: 5.900 − 5.850 = 50 ms próprios.", "Payments: 5,900 − 5,850 = 50 ms of its own.")],
     contexto=tabela([L("Span", "Span"), L("Pai", "Parent"), L("Duração", "Duration")],
       [[L("portão", "gate"), "—", "6.120 ms"], [L("pedidos", "orders"), L("portão", "gate"), "6.080 ms"], [L("estoque", "inventory"), L("pedidos", "orders"), "90 ms"],
        [L("pagamentos", "payments"), L("pedidos", "orders"), "5.900 ms"], [L("antifraude", "anti-fraud"), L("pagamentos", "payments"), "5.850 ms"], [L("fila: publicar", "queue: publish"), L("pedidos", "orders"), "20 ms"]])),
   multipla(L("Quais campos podem ir no log estruturado de cada requisição?", "Which fields may go into each request's structured log?"),
     [(L("trace_id e span_id", "trace_id and span_id"), True),
      (L("rota, método, status e duração em ms", "route, method, status and duration in ms"), True),
      (L("cliente_id (identificador interno, sem nome)", "cliente_id (internal identifier, no name)"), True),
      (L("o cabeçalho Authorization completo", "the full Authorization header"), False),
      (L("o corpo do pedido com CPF e endereço", "the request body with CPF and address"), False),
      (L("o código do erro e a classe da exceção", "the error code and the exception class"), True)],
     L("Log é lido por muita gente e guardado por muito tempo: tudo que entra nele vaza com ele. Registre o que ajuda a investigar (ids de trace, rota, status, duração, código de erro, um id interno do cliente) e deixe de fora token, senha, documento, endereço e cartão. A LGPD também pede que você guarde só o necessário.", "Logs are read by many people and kept for a long time: whatever goes in leaks along with them. Record what helps investigate (trace ids, route, status, duration, error code, an internal customer id) and leave out tokens, passwords, ID numbers, addresses and cards. Data protection law (LGPD in Brazil) also asks you to keep only what's necessary."),
     [L("Se o log vazar amanhã, o que você não quer que esteja nele?", "If the log leaks tomorrow, what wouldn't you want in it?"), L("Token e dado pessoal ficam de fora; ids e números de operação entram.", "Tokens and personal data stay out; ids and operational numbers go in.")]),
   classificar(L("Cada regressão abaixo escapou para produção. Qual tipo de teste deveria ter pegado?", "Each regression below slipped into production. Which kind of test should have caught it?"),
     [("unid", L("Unidade", "Unit")), ("contrato", L("Contrato do consumidor", "Consumer contract")), ("integ", L("Integração", "Integration")), ("carga", L("Carga", "Load"))],
     [(L("O desconto passou a aceitar 45% (a regra é no máximo 30%)", "The discount started accepting 45% (the rule is at most 30%)"), "unid"),
      (L("O app da Boreal lê `status`, e alguém o renomeou para `estado`", "Boreal's app reads `status`, and someone renamed it to `estado`"), "contrato"),
      (L("A Cupim depende de o 404 vir em application/problem+json", "Cupim relies on 404 coming as application/problem+json"), "contrato"),
      (L("O repositório grava o horário do pedido no fuso errado no banco real", "The repository stores the order time in the wrong time zone in the real database"), "integ"),
      (L("A troca de token com o provedor de identidade de homologação falha", "Token exchange with the staging identity provider fails"), "integ"),
      (L("O p99 de POST /pedidos foi de 300 ms para 2 s com 500 req/s", "POST /pedidos p99 went from 300 ms to 2 s at 500 req/s"), "carga")],
     L("Regra pura se testa em **unidade**, barato e rápido. O que os clientes realmente usam da forma da API, em **contrato do consumidor**. Comportamento que depende de banco, fuso ou provedor real, em **integração**. Limites sob volume, em **carga**. Cada tipo pega o que os outros não veem.", "Pure rules are tested in **unit** tests, cheap and fast. What clients actually use of the API's shape, in **consumer contract** tests. Behaviour that depends on a real database, time zone or provider, in **integration** tests. Limits under volume, in **load** tests. Each kind catches what the others can't see."),
     [L("A regressão é de regra, de forma, de dependência real ou de volume?", "Is the regression about a rule, the shape, a real dependency or volume?"), L("Renomear campo não muda regra nenhuma, mas quebra quem lê.", "Renaming a field changes no rule, but breaks whoever reads it.")]),
   bancada(L("Prepare o sistema para a próxima madrugada: achar o pedido lento, passar na auditoria de logs e alertar pela cauda certa.", "Get the system ready for the next early morning: find the slow request, pass the log audit and alert on the right tail."),
     [("id", L("Identificador entre serviços", "Identifier across services"), [("novo", L("cada serviço gera o seu X-Request-Id", "each service generates its own X-Request-Id")), ("trace", L("propagar traceparent (W3C)", "propagate traceparent (W3C)"))]),
      ("log", L("Formato do log", "Log format"), [("texto", L("texto livre com o corpo inteiro", "free text with the whole body")), ("json_tudo", L("JSON com corpo e cabeçalhos inteiros", "JSON with full body and headers")), ("json", L("JSON com campos fixos, sem corpo nem segredos", "JSON with fixed fields, no body or secrets"))]),
      ("alerta", L("Alerta de latência", "Latency alert"), [("media", L("média de 5 min > 500 ms", "5 min mean > 500 ms")), ("p99", L("p99 de 5 min > 800 ms ou erros > 1%", "5 min p99 > 800 ms or errors > 1%")), ("max", L("qualquer pedido > 2 s", "any request > 2 s"))]),
      ("amostra", L("Amostragem de traces", "Trace sampling"), [("cabeca", L("1%, decidido na entrada", "1%, decided on entry")), ("cauda", L("na cauda: todos os lentos (> 1 s) e com erro, mais 1% do resto", "tail-based: every slow (> 1 s) and failed one, plus 1% of the rest"))])],
     {"id": "novo", "log": "texto", "alerta": "media", "amostra": "cabeca"},
     [teste(L("Investigar o pedido lento da Boreal", "Investigate Boreal's slow request"), "Boreal: \"POST /pedidos às 03h07 levou 6 s, pedido #7718\"",
        [caso({"id": "novo"}, L("3 ids diferentes em 3 serviços. 40 minutos cruzando horários na mão, sem certeza de que é o mesmo pedido.", "3 different ids in 3 services. 40 minutes matching timestamps by hand, with no certainty it's the same request."), False),
         caso({"log": "texto"}, L("Trace achado, mas não dá para filtrar os logs por trace_id nem por duração: grep em texto livre de 4 GB.", "Trace found, but logs can't be filtered by trace_id or duration: grep through 4 GB of free text."), False),
         caso({"amostra": "cabeca"}, L("trace 4bf92f… não está no coletor: caiu nos 99% descartados na entrada. Os logs aparecem por trace_id, mas sem a árvore de spans.", "trace 4bf92f… isn't in the collector: it fell into the 99% dropped on entry. The logs show up by trace_id, but without the span tree."), False),
         caso({}, L("trace 4bf92f… · antifraude 5,8 s de tempo próprio · log do span: \"lista de bloqueio recarregando\"", "trace 4bf92f… · anti-fraud 5.8 s self time · span log: \"blocklist reloading\""), True)]),
      teste(L("Auditoria de segurança dos logs", "Security audit of the logs"), "busca por padrões de token, CPF e cartão nos logs dos últimos 30 dias",
        [caso({"log": ["texto", "json_tudo"]}, "Authorization: Bearer eyJhbGciOiJSUzI1NiIs…\ncpf: 123.456.789-…  (18 mil ocorrências)\n← tokens válidos e dados pessoais nos logs", False),
         caso({}, L("Nenhum segredo encontrado. cliente_id interno, sem nome nem documento.", "No secrets found. Internal cliente_id, no name or document."), True)]),
      teste(L("Cauda lenta: 2% dos pedidos em 6 s", "Slow tail: 2% of requests at 6 s"), "03h00–03h05 · 98% dos pedidos em 120 ms, 2% em 6 s",
        [caso({"alerta": "media"}, L("Média de 238 ms: nenhum alerta. A Boreal descobre antes de nós.", "Mean of 238 ms: no alert. Boreal finds out before we do."), False),
         caso({"alerta": "max"}, L("Este alerta já disparou 41 vezes nesta semana por pedidos isolados; o plantão silenciou e ninguém viu.", "This alert has already fired 41 times this week for isolated requests; on-call muted it and nobody saw."), False),
         caso({}, L("p99 = 6,0 s > 800 ms: alerta às 03h04, antes da reclamação.", "p99 = 6.0 s > 800 ms: alert at 03:04, before the complaint."), True)])],
     {"id": "trace", "log": "json", "alerta": "p99", "amostra": "cauda"},
     L("Sem um id que atravesse os serviços, não existe “o pedido #7718” nos logs; o traceparent resolve isso e ainda é padrão. JSON só ajuda se os campos forem fixos e filtráveis, e JSON com corpo inteiro vaza exatamente como texto livre. Com 98% em 120 ms e 2% em 6 s, a média é 0,98 × 120 + 0,02 × 6.000 ≈ 238 ms, verde; o p99 é 6 s. Alerta por pedido isolado vira ruído e acaba silenciado. E amostragem decidida na entrada joga fora justamente o pedido raro e lento; a de cauda decide no fim, quando já se sabe quanto durou.", "Without an id that crosses services, “order #7718” doesn't exist in the logs; traceparent fixes that and is a standard. JSON only helps if the fields are fixed and filterable, and JSON with the whole body leaks exactly like free text. With 98% at 120 ms and 2% at 6 s, the mean is 0.98 × 120 + 0.02 × 6,000 ≈ 238 ms, green; the p99 is 6 s. Alerting on single requests becomes noise and ends up muted. And sampling decided on entry throws away exactly the rare, slow request; tail-based sampling decides at the end, once the duration is known."),
     [L("Cada teste derruba campos diferentes. Leia as três respostas antes de mudar tudo.", "Each test breaks different fields. Read all three responses before changing everything."), L("Propagar traceparent, JSON enxuto, alerta por percentil e erro, e amostragem na cauda.", "Propagate traceparent, lean JSON, alert on percentile and errors, and tail-based sampling.")])],
  escolha(L("Depois de um deploy, GET /pedidos passou a fazer uma consulta ao banco por item (N+1). Todos os testes de unidade, que usam um repositório falso, passaram. Qual teste pega isso antes de produção sem rodar uma carga completa?", "After a deploy, GET /pedidos started making one database query per item (N+1). All unit tests, which use a fake repository, passed. Which test catches this before production without running a full load test?"),
     [(L("Integração com banco real contando consultas por requisição", "Integration test counting database queries per request"), True, L("Isso: “listar 50 pedidos faz no máximo 3 consultas” é uma asserção barata que pega o N+1 na hora.", "Yes: “listing 50 orders makes at most 3 queries” is a cheap assertion that catches the N+1 straight away.")),
      (L("Mais testes de unidade cobrindo a listagem com o repositório falso", "More unit tests covering the listing with the fake repository"), False, L("O falso responde sem consultar nada: o N+1 fica invisível.", "The fake answers without querying anything: the N+1 stays invisible.")),
      (L("Teste de contrato do consumidor da listagem", "Consumer contract test on the listing"), False, L("A forma da resposta não mudou; o contrato continua passando.", "The response shape didn't change; the contract still passes."))],
     L("Escolha o teste pelo tipo de regressão. N+1 é comportamento com a dependência real, e se mede contando chamadas: um teste de integração com um limite de consultas por requisição custa pouco e falha no CI.", "Choose the test by the kind of regression. N+1 is behaviour with the real dependency, and it's measured by counting calls: an integration test with a per-request query limit costs little and fails in CI."),
     [L("Quem consegue ver quantas consultas foram feitas: o falso ou o banco de verdade?", "Who can see how many queries were made: the fake or the real database?"), L("Uma asserção sobre o número de consultas por requisição.", "An assertion on the number of queries per request.")]),
  L("Propague o **traceparent**, logue em **JSON sem segredos** e alerte por **percentil e erro**, nunca pela média.", "Propagate **traceparent**, log in **JSON without secrets** and alert on **percentile and errors**, never on the mean."),
  [escolha(L("Por que a média de latência engana?", "Why does mean latency mislead?"),
     [(L("Ela esconde a cauda lenta entre os pedidos rápidos", "It hides the slow tail among the fast requests"), True, L("Isso: 2% em 6 s mal mexem na média.", "Right: 2% at 6 s barely move the mean.")),
      (L("Ela é sempre maior que o p99 da mesma janela de tempo", "It's always higher than the p99 over the same time window"), False, L("Costuma ser bem menor que o p99.", "It's usually much lower than the p99.")),
      (L("Ela só pode ser medida a cada hora", "It can only be measured hourly"), False, L("Mede-se em qualquer janela; o problema é o que ela esconde.", "It can be measured over any window; the problem is what it hides."))],
     L("Média esconde cauda; percentil mostra.", "The mean hides the tail; percentiles show it."), [L("Pense em 2% em 6 s.", "Think of 2% at 6 s."), L("Média ≈ 238 ms.", "Mean ≈ 238 ms.")])],
  resumo=L("Pedidos lentos de 6 s escapam do painel pela média, os ids não se cruzam entre serviços e os logs vazam tokens.", "6 s requests slip past the dashboard via the mean, ids don't match across services and the logs leak tokens.")))

# ---------- m11c · Oficina: prazo, disjuntor e trace escritos à mão ----------
_ESTOQUE11 = r"""// ---- Estoque simulado (não mexa) ----
// Cada chamada consome o próximo comportamento de ctx.dados.estoque e fica registrada em ctx.dados.chamadas.
function chamarEstoque(ctx, item, { prazoMs, cabecalhos } = {}) {
  const plano = (ctx.dados.estoque || []).shift() || { ms: 80, status: 200, corpo: { item, disponivel: 0 } };
  (ctx.dados.chamadas ??= []).push({ item, prazoMs, cabecalhos });
  if (!(prazoMs > 0)) throw new Error(`chamada sem prazo: a conexão ficou pendurada ${plano.ms} ms no estoque`);
  if (plano.ms > prazoMs) return { erro: "timeout", ms: prazoMs };
  return { status: plano.status, corpo: plano.corpo, ms: plano.ms };
}
"""

_TRACE11 = _ESTOQUE11 + r"""function registrar(ctx, evento) { (ctx.dados.log ??= []).push(evento); } // o coletor lê ctx.dados.log
function novoTraceId(ctx) { ctx.dados.seqTrace = (ctx.dados.seqTrace || 0) + 1; return "a7" + String(ctx.dados.seqTrace).padStart(30, "0"); }
function novoSpanId(ctx) { ctx.dados.seqSpan = (ctx.dados.seqSpan || 0) + 1; return "5b" + String(ctx.dados.seqSpan).padStart(14, "0"); }
"""

_PRAZO11_INI = _TRACE11 + r"""
const PRAZO_MAXIMO_MS = 2000; // nunca esperamos mais que isto, diga o cliente o que disser
const GASTO_LOCAL_MS = 100;   // o que este serviço gasta antes de chamar o estoque

// GET /disponibilidade/semente-12  ·  cabeçalhos: x-prazo-ms (orçamento que resta ao chamador), traceparent
function tratar(pedido, ctx) {
  const item = pedido.caminho.split("/")[2];
  // TODO: calcular o prazo que sobra e repassá-lo em prazoMs; prazo esgotado → 504 sem chamar
  // TODO: continuar o trace (mesmo trace-id, nosso span como pai) ou começar um novo se não vier um válido
  // TODO: registrar(ctx, { trace_id, status, resultado }) em toda resposta
  const r = chamarEstoque(ctx, item, { cabecalhos: {} });
  return { status: 200, cabecalhos: { "content-type": "application/json" }, corpo: r.corpo };
}
"""

_PRAZO11_SOL = _TRACE11 + r"""
const PRAZO_MAXIMO_MS = 2000;
const GASTO_LOCAL_MS = 100;
const TRACEPARENT = /^00-([0-9a-f]{32})-([0-9a-f]{16})-([0-9a-f]{2})$/;

function lerTrace(valor) {
  const m = TRACEPARENT.exec(valor || "");
  if (!m || /^0+$/.test(m[1]) || /^0+$/.test(m[2])) return null; // ids só com zeros são inválidos
  return { traceId: m[1], flags: m[3] };
}

function problema(status, title, detail) {
  return { status, cabecalhos: { "content-type": "application/problem+json" }, corpo: { type: "about:blank", title, status, detail } };
}

function tratar(pedido, ctx) {
  const item = pedido.caminho.split("/")[2];
  const recebido = lerTrace(pedido.cabecalhos.traceparent);
  const traceId = recebido ? recebido.traceId : novoTraceId(ctx);
  const flags = recebido ? recebido.flags : "01";
  const spanId = novoSpanId(ctx);

  const bruto = pedido.cabecalhos["x-prazo-ms"];
  const pedidoMs = bruto !== undefined && Number.isFinite(Number(bruto)) ? Number(bruto) : PRAZO_MAXIMO_MS;
  const prazoMs = Math.min(pedidoMs, PRAZO_MAXIMO_MS) - GASTO_LOCAL_MS;
  const base = { trace_id: traceId, span_id: spanId, rota: "GET /disponibilidade/{item}", dependencia: "estoque" };

  if (prazoMs <= 0) {
    registrar(ctx, { ...base, status: 504, resultado: "prazo_esgotado" });
    return problema(504, "Prazo esgotado", "o orçamento acabou antes de chamar o estoque");
  }
  const r = chamarEstoque(ctx, item, { prazoMs, cabecalhos: { traceparent: `00-${traceId}-${spanId}-${flags}` } });
  if (r.erro) {
    registrar(ctx, { ...base, status: 504, resultado: "timeout", estoque_ms: r.ms });
    return problema(504, "O estoque não respondeu a tempo", `sem resposta em ${prazoMs} ms`);
  }
  registrar(ctx, { ...base, status: 200, resultado: "ok", estoque_ms: r.ms });
  return { status: 200, cabecalhos: { "content-type": "application/json" }, corpo: r.corpo };
}
"""

_DISJ11_INI = _ESTOQUE11 + r"""
const PRAZO_MS = 800;

// GET /disponibilidade/semente-12
function tratar(pedido, ctx) {
  const item = pedido.caminho.split("/")[2];
  // TODO: disjuntor em ctx.dados.disjuntor: abre com 3 falhas seguidas, meio-aberto depois de 30 s
  // TODO: resposta degradada: último valor do cache marcado com degradado: true, ou 503 com Retry-After
  const r = chamarEstoque(ctx, item, { prazoMs: PRAZO_MS, cabecalhos: {} });
  if (r.erro || r.status >= 500) {
    return { status: 503, cabecalhos: { "content-type": "application/problem+json" }, corpo: { title: "Estoque indisponível", status: 503 } };
  }
  return { status: 200, cabecalhos: { "content-type": "application/json" }, corpo: r.corpo };
}
"""

_DISJ11_SOL = _ESTOQUE11 + r"""
const PRAZO_MS = 800;
const FALHAS_PARA_ABRIR = 3;
const ABERTO_MS = 30000;

function degradar(ctx, item, retryAfter) {
  const guardado = (ctx.dados.cache || {})[item];
  if (guardado) {
    return { status: 200, cabecalhos: { "content-type": "application/json" },
             corpo: { item, disponivel: guardado.disponivel, degradado: true, atualizadoEm: new Date(guardado.em).toISOString() } };
  }
  const cabecalhos = { "content-type": "application/problem+json" };
  if (retryAfter) cabecalhos["retry-after"] = String(retryAfter);
  return { status: 503, cabecalhos, corpo: { type: "about:blank", title: "Estoque indisponível", status: 503 } };
}

function tratar(pedido, ctx) {
  const item = pedido.caminho.split("/")[2];
  const d = (ctx.dados.disjuntor ??= { estado: "fechado", falhas: 0, abertoEm: 0 });
  const agora = ctx.agora();

  if (d.estado === "aberto") {
    const resta = d.abertoEm + ABERTO_MS - agora;
    if (resta > 0) return degradar(ctx, item, Math.ceil(resta / 1000)); // nem chama
    d.estado = "meio-aberto"; // passou o tempo: deixa UMA chamada de teste
  }

  const r = chamarEstoque(ctx, item, { prazoMs: PRAZO_MS, cabecalhos: {} });
  if (r.erro || r.status >= 500) {
    d.falhas += 1;
    if (d.estado === "meio-aberto" || d.falhas >= FALHAS_PARA_ABRIR) {
      d.estado = "aberto";
      d.abertoEm = agora;
      return degradar(ctx, item, ABERTO_MS / 1000);
    }
    return degradar(ctx, item, null);
  }
  d.estado = "fechado";
  d.falhas = 0;
  (ctx.dados.cache ??= {})[item] = { disponivel: r.corpo.disponivel, em: agora };
  return { status: 200, cabecalhos: { "content-type": "application/json" }, corpo: r.corpo };
}
"""

_PAG11 = r"""// ---- Parceiro de pagamentos simulado (não mexa) ----
function chamarPagamentos(ctx, { prazoMs, cabecalhos, corpo } = {}) {
  const plano = (ctx.dados.pagamentos || []).shift() || { ms: 300, status: 201, corpo: { id: "pag_1", status: "aprovado" } };
  (ctx.dados.chamadas ??= []).push({ prazoMs, cabecalhos });
  if (!(prazoMs > 0)) throw new Error("chamada sem prazo");
  if (plano.ms > prazoMs) return { erro: "timeout", ms: prazoMs };
  return { status: plano.status, cabecalhos: plano.cabecalhos || {}, corpo: plano.corpo, ms: plano.ms };
}
function esperar(ctx, ms) { (ctx.dados.esperas ??= []).push(ms); } // espera simulada: só registra
"""

_PAG11_INI = _PAG11 + r"""
const ORCAMENTO_MAXIMO_MS = 3000;

// POST /pagamentos  ·  cabeçalhos: idempotency-key, x-prazo-ms
function tratar(pedido, ctx) {
  // TODO: 428 sem Idempotency-Key; no máximo UMA nova tentativa, só para 503 ou timeout,
  //       dentro do orçamento, esperando Retry-After (ou 200 ms) e com a MESMA chave
  const r = chamarPagamentos(ctx, { prazoMs: ORCAMENTO_MAXIMO_MS, cabecalhos: {}, corpo: pedido.corpo });
  if (r.erro) return { status: 504, cabecalhos: { "content-type": "application/problem+json" }, corpo: { title: "Pagamentos não respondeu", status: 504 } };
  return { status: r.status, cabecalhos: { "content-type": "application/json" }, corpo: r.corpo };
}
"""

_PAG11_SOL = _PAG11 + r"""
const ORCAMENTO_MAXIMO_MS = 3000;
const ESPERA_PADRAO_MS = 200;
const MINIMO_PARA_TENTAR_MS = 300;

function problema(status, title, extra = {}) {
  return { status, cabecalhos: { "content-type": "application/problem+json", ...extra }, corpo: { type: "about:blank", title, status } };
}

function tratar(pedido, ctx) {
  const chave = pedido.cabecalhos["idempotency-key"];
  if (!chave) return problema(428, "Idempotency-Key é obrigatória neste POST");

  const bruto = pedido.cabecalhos["x-prazo-ms"];
  const pedidoMs = bruto !== undefined && Number.isFinite(Number(bruto)) ? Number(bruto) : ORCAMENTO_MAXIMO_MS;
  const orcamento = Math.min(pedidoMs, ORCAMENTO_MAXIMO_MS);
  if (orcamento <= 0) return problema(504, "Prazo esgotado");

  let gasto = 0, r;
  for (let tentativa = 1; tentativa <= 2; tentativa++) {
    r = chamarPagamentos(ctx, { prazoMs: orcamento - gasto, cabecalhos: { "idempotency-key": chave }, corpo: pedido.corpo });
    gasto += r.ms;
    const transitorio = r.erro === "timeout" || r.status === 503;
    if (!transitorio || tentativa === 2) break;
    const ra = Number(r.cabecalhos && r.cabecalhos["retry-after"]);
    const espera = ra > 0 ? ra * 1000 : ESPERA_PADRAO_MS;
    if (gasto + espera + MINIMO_PARA_TENTAR_MS > orcamento) break; // não cabe: devolve já
    esperar(ctx, espera);
    gasto += espera;
  }
  if (r.erro) return problema(504, "Pagamentos não respondeu a tempo");
  if (r.status === 503) return problema(503, "Pagamentos indisponível", r.cabecalhos["retry-after"] ? { "retry-after": r.cabecalhos["retry-after"] } : {});
  return { status: r.status, cabecalhos: { "content-type": "application/json" }, corpo: r.corpo };
}
"""

_TP11 = "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01"
_TRACE_NOVO11 = "a7" + "1".zfill(30)
_SPAN1_11 = "5b" + "1".zfill(14)
_OK11 = {"ms": 80, "status": 200, "corpo": {"item": "semente-12", "disponivel": 340}}
_LENTO11 = {"ms": 25000, "status": 200, "corpo": {"item": "semente-12", "disponivel": 340}}
_T11 = {"ms": 5000, "status": 200, "corpo": {"item": "semente-12", "disponivel": 0}}
_F503_11 = {"ms": 20, "status": 503, "corpo": {"title": "estoque sobrecarregado"}}

def _disp11(cab=None, avancar=None, espera=None):
    return passo({"metodo": "GET", "rota": "/disponibilidade/semente-12", "cabecalhos": cab or {}}, espera or {}, avancar=avancar)

def _dd11(estoque, **extra):
    return {"estoque": [dict(x) for x in estoque], "chamadas": [], "log": [], **extra}

def _pag11(cab, espera):
    return passo({"metodo": "POST", "rota": "/pagamentos", "cabecalhos": {"Content-Type": "application/json", **cab}, "corpo": {"pedido": "4512", "valor_centavos": 1250}}, espera)

M.append(missao("m11c", 11, L("O disjuntor que o Tico escreveu", "The breaker Tico wrote"), "tico",
  L("Depois da noite de sexta, o Tico se oferece: “Deixa que eu escrevo a chamada ao estoque direito.” O serviço novo `GET /disponibilidade/{item}` é chamado pelo portão, que repassa no cabeçalho `x-prazo-ms` quanto tempo ainda resta do pedido do usuário e manda o `traceparent`. Na primeira versão do Tico, a chamada não tinha prazo, o trace começava do zero em cada serviço, e quando o estoque caiu às 22h03 cada um dos 50 pedidos por segundo continuou batendo nele. A Dona Ruth deixa um bilhete: “Prazo, disjuntor, trace. Nessa ordem. E com teste.”",
    "After Friday night, Tico volunteers: “Let me write the inventory call properly.” The new service `GET /disponibilidade/{item}` is called by the gate, which passes on, in the `x-prazo-ms` header, how much time is left of the user's request, and sends the `traceparent`. In Tico's first version, the call had no deadline, the trace started from scratch in each service, and when inventory went down at 22:03 every one of the 50 requests per second kept hammering it. Ruth leaves a note: “Deadline, breaker, trace. In that order. And with tests.”"),
  L("Na prática, resiliência é um punhado de regras escritas no cliente da dependência. O **prazo** chega com o pedido e só diminui: desconte o que você já gastou, ponha um teto próprio (não confie no cliente sem limite) e, se não sobrou nada, responda já sem chamar. O **trace** continua: mesmo trace-id, o seu span como pai, e um `traceparent` inválido (inclusive com id só de zeros) é descartado e começa um novo. Todo log leva o `trace_id`. O **disjuntor** é uma pequena máquina de estados guardada fora da requisição: conta falhas **seguidas**, abre, responde sem chamar até o tempo passar, deixa **uma** chamada de teste e decide. Enquanto ele está aberto, a resposta **degradada** precisa ser honesta: dado velho marcado como velho, ou 503 com `Retry-After` dizendo quando tentar.",
    "In practice, resilience is a handful of rules written into the dependency's client. The **deadline** arrives with the request and only shrinks: take off what you've already spent, apply your own ceiling (don't trust the client without a limit) and, if nothing is left, answer straight away without calling. The **trace** carries on: same trace-id, your span as the parent, and an invalid `traceparent` (including an all-zero id) is discarded and a new one is started. Every log line carries the `trace_id`. The **breaker** is a small state machine kept outside the request: it counts **consecutive** failures, opens, answers without calling until the time is up, lets **one** test call through and decides. While it's open, the **degraded** response has to be honest: old data marked as old, or a 503 with `Retry-After` saying when to try."),
  [termo(L("Orçamento de tempo", "Time budget"), L("O que resta do prazo do pedido original; cada salto desconta o que gastou e repassa o resto.", "What's left of the original request's deadline; each hop takes off what it spent and passes on the rest.")),
   termo(L("Resposta degradada", "Degraded response"), L("O que o serviço devolve quando a dependência falha: dado em cache marcado como tal, ou 503 com Retry-After.", "What the service returns when the dependency fails: cached data marked as such, or a 503 with Retry-After.")),
   termo(L("Falhas seguidas", "Consecutive failures"), L("Contagem que zera a cada sucesso; é o que decide abrir o disjuntor neste serviço.", "A count that resets on every success; it's what decides to open the breaker in this service."))],
  [oficina(L("Escreva a chamada com prazo e trace. O prazo para o estoque é `min(x-prazo-ms, 2000) − 100` (sem cabeçalho, vale 2000); se der 0 ou menos, responda 504 em problem+json sem chamar. Repasse `traceparent` (nome em minúsculas) com o mesmo trace-id e flags e o seu span (`novoSpanId`) como pai; se o recebido for ausente ou inválido, use `novoTraceId` e flags `01`. Timeout do estoque vira 504 em problem+json. Em toda resposta, chame `registrar(ctx, {...})` com pelo menos `trace_id`, `status` e `resultado` (`\"ok\"`, `\"timeout\"` ou `\"prazo_esgotado\"`).",
       "Write the call with a deadline and a trace. Inventory's deadline is `min(x-prazo-ms, 2000) − 100` (with no header, it's 2000); if that gives 0 or less, answer 504 in problem+json without calling. Pass on `traceparent` (lowercase name) with the same trace-id and flags and your span (`novoSpanId`) as the parent; if the incoming one is missing or invalid, use `novoTraceId` and flags `01`. An inventory timeout becomes a 504 in problem+json. On every response, call `registrar(ctx, {...})` with at least `trace_id`, `status` and `resultado` (`\"ok\"`, `\"timeout\"` or `\"prazo_esgotado\"`)."),
     _PRAZO11_INI,
     [{"nome": L("O prazo desce com o pedido e tem teto; o trace continua", "The deadline travels down and has a ceiling; the trace carries on"), "dados": _dd11([_OK11]),
       "passos": [_disp11({"x-prazo-ms": "1500", "traceparent": _TP11}, espera={"status": 200, "campos": {"disponivel": 340},
                    "dados": {"chamadas.0.prazoMs": 1400, "chamadas.0.cabecalhos.traceparent": f"00-4bf92f3577b34da6a3ce929d0e0e4736-{_SPAN1_11}-01", "log.0.trace_id": "4bf92f3577b34da6a3ce929d0e0e4736", "log.0.resultado": "ok"}}),
                  _disp11({"x-prazo-ms": "9000", "traceparent": _TP11}, espera={"status": 200, "dados": {"chamadas.1.prazoMs": 1900}})]},
      {"nome": L("Sem traceparent, começa um trace novo", "No traceparent: a new trace starts"), "dados": _dd11([_OK11]),
       "passos": [_disp11({}, espera={"status": 200, "dados": {"chamadas.0.prazoMs": 1900, "chamadas.0.cabecalhos.traceparent": f"00-{_TRACE_NOVO11}-{_SPAN1_11}-01", "log.0.trace_id": _TRACE_NOVO11}})]},
      {"nome": L("traceparent com trace-id só de zeros não é repassado", "A traceparent with an all-zero trace-id isn't passed on"), "dados": _dd11([_OK11]),
       "passos": [_disp11({"x-prazo-ms": "1500", "traceparent": "00-00000000000000000000000000000000-00f067aa0ba902b7-01"}, espera={"status": 200, "dados": {"chamadas.0.cabecalhos.traceparent": f"00-{_TRACE_NOVO11}-{_SPAN1_11}-01"}})]},
      {"nome": L("O estoque passou do prazo: 504 e o trace no log", "Inventory overran the deadline: 504 and the trace in the log"), "dados": _dd11([_LENTO11]),
       "passos": [_disp11({"x-prazo-ms": "1500", "traceparent": _TP11}, espera={"status": 504, "cabecalhos": {"Content-Type": "application/problem+json"},
                    "dados": {"chamadas.0.prazoMs": 1400, "log.0.resultado": "timeout", "log.0.trace_id": "4bf92f3577b34da6a3ce929d0e0e4736"}})]},
      {"nome": L("Prazo já gasto: nem chama o estoque", "Deadline already spent: don't even call inventory"), "dados": _dd11([_OK11]),
       "passos": [_disp11({"x-prazo-ms": "80", "traceparent": _TP11}, espera={"status": 504, "dados": {"chamadas.length": 0, "log.0.resultado": "prazo_esgotado"}})]}],
     _PRAZO11_SOL,
     L("Três decisões pequenas fazem a diferença. O prazo é `min(recebido, 2000) − 100`: o teto protege contra um cliente que manda 9000, e o desconto garante que o estoque não trabalhe depois que o portão já desistiu. Com 80 ms restantes, o certo é responder 504 na hora, sem gastar uma conexão. O `traceparent` mantém o trace-id e troca o pai pelo seu span; um id só de zeros é inválido pela W3C e precisa virar um trace novo, senão milhares de pedidos sem relação aparecem como um só no coletor. E o log com `trace_id` é o que liga a reclamação das 22h03 ao pedido certo.",
       "Three small decisions make the difference. The deadline is `min(received, 2000) − 100`: the ceiling protects against a client sending 9000, and the deduction makes sure inventory doesn't work after the gate has already given up. With 80 ms left, the right thing is to answer 504 at once, without using up a connection. `traceparent` keeps the trace-id and swaps the parent for your span; an all-zero id is invalid under W3C and has to become a new trace, or thousands of unrelated requests show up as one in the collector. And the log with `trace_id` is what links the 22:03 complaint to the right request."),
     [L("Escreva primeiro uma função `lerTrace(valor)` que devolve `{traceId, flags}` ou `null`. O que torna um traceparent inválido?", "First write a `lerTrace(valor)` function that returns `{traceId, flags}` or `null`. What makes a traceparent invalid?"),
      L("`/^00-([0-9a-f]{32})-([0-9a-f]{16})-([0-9a-f]{2})$/` e recuse ids só de zeros. O prazo: `Math.min(Number(cab ?? 2000), 2000) - 100`; se `<= 0`, `registrar` e 504.", "`/^00-([0-9a-f]{32})-([0-9a-f]{16})-([0-9a-f]{2})$/` and reject all-zero ids. The deadline: `Math.min(Number(cab ?? 2000), 2000) - 100`; if `<= 0`, `registrar` and 504.")]),
   numero(L("O estoque fica fora do ar por um minuto inteiro, com 50 pedidos por segundo. Sem disjuntor, são 3.000 chamadas a ele nesse minuto. Com o disjuntor da próxima oficina (abre com 3 falhas seguidas, fica aberto 30 s, depois deixa passar 1 chamada de teste, que falha e reabre por mais 30 s), quantas chamadas chegam ao estoque nesse minuto?", "Inventory is down for a whole minute, with 50 requests per second. Without a breaker, that's 3,000 calls to it in that minute. With the next workshop's breaker (opens on 3 consecutive failures, stays open 30 s, then lets 1 test call through, which fails and reopens it for another 30 s), how many calls reach inventory in that minute?"),
     4, L("As 3 primeiras falham e abrem o disjuntor nos primeiros 60 ms. Aos 30 s, passa **1** chamada de teste, que falha e reabre por mais 30 s, até depois do fim do minuto. Total: 3 + 1 = **4** chamadas, contra 3.000. O estoque ganha ar para voltar, e os usuários recebem uma resposta em milissegundos em vez de esperar o prazo inteiro.", "The first 3 fail and open the breaker within the first 60 ms. At 30 s, **1** test call goes through, fails and reopens it for another 30 s, until after the minute is over. Total: 3 + 1 = **4** calls, against 3,000. Inventory gets room to recover, and users get an answer in milliseconds instead of waiting out the whole deadline."),
     [L("Quantas chamadas passam antes de abrir, e quantas vezes o meio-aberto acontece dentro do minuto?", "How many calls go through before it opens, and how many times does half-open happen within the minute?"),
      L("3 para abrir, 1 de teste aos 30 s; o próximo teste seria aos 60 s, já fora.", "3 to open, 1 test at 30 s; the next test would be at 60 s, already outside.")],
     tolerancia=0.1, dica_erro=L("Enquanto aberto, nenhuma chamada passa; só a de teste, uma vez a cada 30 s.", "While open, no call goes through; only the test call, once every 30 s.")),
   oficina(L("Escreva o disjuntor em `ctx.dados.disjuntor` (ele persiste entre os pedidos; o relógio é `ctx.agora()`). Fechado: chama com prazo de 800 ms; 3 falhas **seguidas** (timeout ou 5xx) abrem; um sucesso zera a contagem e grava `ctx.dados.cache[item] = {disponivel, em}`. Aberto: não chama; responde degradado até completar 30 s. Depois, meio-aberto: deixa passar **uma** chamada; sucesso fecha, falha reabre por mais 30 s. Resposta degradada: se houver cache, 200 com `{item, disponivel, degradado: true, atualizadoEm}` (ISO 8601); se não, 503 em problem+json, com `Retry-After` em segundos até o próximo teste quando o disjuntor estiver aberto.",
       "Write the breaker in `ctx.dados.disjuntor` (it persists between requests; the clock is `ctx.agora()`). Closed: call with an 800 ms deadline; 3 **consecutive** failures (timeout or 5xx) open it; a success resets the count and stores `ctx.dados.cache[item] = {disponivel, em}`. Open: don't call; answer degraded until 30 s have passed. Then half-open: let **one** call through; success closes, failure reopens for another 30 s. Degraded response: if there's a cache entry, 200 with `{item, disponivel, degradado: true, atualizadoEm}` (ISO 8601); if not, a 503 in problem+json, with `Retry-After` in seconds until the next test while the breaker is open."),
     _DISJ11_INI,
     [{"nome": L("Três falhas seguidas abrem; a quarta nem chama", "Three consecutive failures open it; the fourth doesn't even call"), "dados": _dd11([_T11, _T11, _F503_11]),
       "passos": [_disp11(espera={"status": 503}), _disp11(espera={"status": 503}), _disp11(espera={"status": 503, "cabecalhos": {"Retry-After": "30"}}),
                  _disp11(espera={"status": 503, "cabecalhos": {"Retry-After": "30"}, "dados": {"chamadas.length": 3}})]},
      {"nome": L("Aberto com cache: dado velho, marcado como velho", "Open with a cache: old data, marked as old"), "dados": _dd11([_T11, _T11, _T11], cache={"semente-12": {"disponivel": 340, "em": 1797850500000}}),
       "passos": [_disp11(espera={"status": 200, "campos": {"degradado": True}}), _disp11(espera={"status": 200}), _disp11(espera={"status": 200}),
                  _disp11(espera={"status": 200, "campos": {"disponivel": 340, "degradado": True, "atualizadoEm": "2026-12-21T10:55:00.000Z"}, "dados": {"chamadas.length": 3}})]},
      {"nome": L("Depois de 30 s, uma chamada de teste; deu certo, fecha", "After 30 s, one test call; it works, so it closes"),
       "dados": _dd11([_T11, _T11, _T11, {"ms": 60, "status": 200, "corpo": {"item": "semente-12", "disponivel": 290}}, {"ms": 60, "status": 200, "corpo": {"item": "semente-12", "disponivel": 280}}]),
       "passos": [_disp11(espera={"status": 503}), _disp11(espera={"status": 503}), _disp11(espera={"status": 503}),
                  _disp11(avancar=10, espera={"status": 503, "cabecalhos": {"Retry-After": "20"}, "dados": {"chamadas.length": 3}}),
                  _disp11(avancar=20, espera={"status": 200, "campos": {"disponivel": 290}, "naoTem": ["degradado"], "dados": {"chamadas.length": 4}}),
                  _disp11(espera={"status": 200, "campos": {"disponivel": 280}, "dados": {"chamadas.length": 5}})]},
      {"nome": L("O teste no meio-aberto falhou: reabre por mais 30 s", "The half-open test failed: it reopens for another 30 s"), "dados": _dd11([_T11, _T11, _T11, _F503_11]),
       "passos": [_disp11(espera={"status": 503}), _disp11(espera={"status": 503}), _disp11(espera={"status": 503}),
                  _disp11(avancar=30, espera={"status": 503, "cabecalhos": {"Retry-After": "30"}, "dados": {"chamadas.length": 4}}),
                  _disp11(avancar=5, espera={"status": 503, "cabecalhos": {"Retry-After": "25"}, "dados": {"chamadas.length": 4}})]},
      {"nome": L("Um sucesso no meio zera a contagem e renova o cache", "A success in between resets the count and refreshes the cache"),
       "dados": _dd11([_T11, _T11, {"ms": 60, "status": 200, "corpo": {"item": "semente-12", "disponivel": 290}}, _T11, _T11, {"ms": 60, "status": 200, "corpo": {"item": "semente-12", "disponivel": 275}}]),
       "passos": [_disp11(espera={"status": 503}), _disp11(espera={"status": 503}), _disp11(espera={"status": 200, "campos": {"disponivel": 290}}),
                  _disp11(espera={"status": 200, "campos": {"disponivel": 290, "degradado": True}}), _disp11(espera={"status": 200}),
                  _disp11(espera={"status": 200, "campos": {"disponivel": 275}, "dados": {"chamadas.length": 6}})]}],
     _DISJ11_SOL,
     L("O estado mora em `ctx.dados.disjuntor`, fora da requisição, com três campos: `estado`, `falhas` e `abertoEm`. No começo de cada pedido, se está aberto e ainda faltam milissegundos, responde degradado sem chamar, com `Retry-After` arredondado para cima. Passado o tempo, vira meio-aberto e deixa a chamada passar; se ela falha, reabre com `abertoEm = agora` (esquecer de renovar a hora faz o disjuntor chamar em todo pedido depois do primeiro teste). Contar falhas totais em vez de seguidas abre o disjuntor num estoque que está só oscilando, que é o que o último teste pega. E o cache marcado com `degradado` e `atualizadoEm` deixa a tela mostrar “estoque de 5 minutos atrás” em vez de um número falso como se fosse atual.",
       "The state lives in `ctx.dados.disjuntor`, outside the request, with three fields: `estado`, `falhas` and `abertoEm`. At the start of each request, if it's open and milliseconds are still left, answer degraded without calling, with `Retry-After` rounded up. Once the time is up, it goes half-open and lets the call through; if it fails, it reopens with `abertoEm = agora` (forgetting to renew the time makes the breaker call on every request after the first test). Counting total failures instead of consecutive ones opens the breaker on an inventory service that's merely flapping, which is what the last test catches. And the cache marked with `degradado` and `atualizadoEm` lets the screen show “stock as of 5 minutes ago” instead of a false number passed off as current."),
     [L("Desenhe as transições antes do código: o que muda em `estado`, `falhas` e `abertoEm` em cada caso?", "Draw the transitions before the code: what changes in `estado`, `falhas` and `abertoEm` in each case?"),
      L("No topo: `if (d.estado === \"aberto\") { const resta = d.abertoEm + 30000 - agora; if (resta > 0) return degradar(ctx, item, Math.ceil(resta / 1000)); d.estado = \"meio-aberto\"; }`. Na falha: `if (d.estado === \"meio-aberto\" || ++d.falhas >= 3) { d.estado = \"aberto\"; d.abertoEm = agora; }`.", "At the top: `if (d.estado === \"aberto\") { const resta = d.abertoEm + 30000 - agora; if (resta > 0) return degradar(ctx, item, Math.ceil(resta / 1000)); d.estado = \"meio-aberto\"; }`. On failure: `if (d.estado === \"meio-aberto\" || ++d.falhas >= 3) { d.estado = \"aberto\"; d.abertoEm = agora; }`.")]),
   escolha(L("Funcionou tão bem que o Tico quer usar o mesmo fallback em `POST /reservas`: com o disjuntor aberto, responder 201 com a última reserva parecida do cache, marcada como degradada. O que você diz?", "It worked so well that Tico wants the same fallback on `POST /reservas`: with the breaker open, answer 201 with the latest similar reservation from the cache, marked as degraded. What do you say?"),
     [(L("Pode, desde que o corpo tenha degradado: true", "Fine, as long as the body has degradado: true"), False, L("O 201 diz que a reserva foi criada. O cliente vai cobrar e despachar uma reserva que não existe.", "The 201 says the reservation was created. The client will charge and ship a reservation that doesn't exist.")),
      (L("Recusar com 503 e Retry-After", "Refuse with 503 and Retry-After"), True, L("Isso: cache serve para leitura. Uma escrita que não aconteceu precisa dizer isso, para o cliente repetir com a mesma Idempotency-Key.", "Right: caching is for reads. A write that didn't happen has to say so, so the client retries with the same Idempotency-Key.")),
      (L("Guardar o pedido e responder 201 agora", "Store the request and answer 201 now"), False, L("Se a reserva vai ser feita depois, o status honesto é 202 com um recurso de status, não 201.", "If the reservation will be made later, the honest status is 202 with a status resource, not 201."))],
     L("Resposta degradada precisa ser verdade. Numa leitura, dado velho marcado como velho é útil. Numa escrita, não existe “versão velha” do efeito: ou ela aconteceu, ou não. Sem o estoque, `POST /reservas` responde 503 com Retry-After; se a equipe quiser aceitar o pedido para processar depois, é 202 com fila e status, uma decisão de produto, não um fallback.", "A degraded response has to be true. On a read, old data marked as old is useful. On a write, there's no “old version” of the effect: either it happened or it didn't. Without inventory, `POST /reservas` answers 503 with Retry-After; if the team wants to accept the request to process later, that's a 202 with a queue and a status resource, a product decision, not a fallback."),
     [L("O que o cliente faz quando recebe 201?", "What does the client do when it gets a 201?"), L("Leitura pode ser velha; escrita ou aconteceu ou não.", "A read can be stale; a write either happened or didn't.")])],
  oficina(L("Caso novo: agora é o serviço de pedidos que chama o parceiro de pagamentos, e esta é a **única** camada que repete. Sem `Idempotency-Key`, responda 428 em problem+json sem chamar. O orçamento é `min(x-prazo-ms, 3000)` (sem cabeçalho, 3000), e cada chamada recebe em `prazoMs` só o que sobrou. Faça no máximo **uma** nova tentativa, só para 503 ou timeout, com a **mesma** chave: espere `Retry-After` (em segundos) ou 200 ms com `esperar(ctx, ms)`, mas só se depois da espera ainda sobrarem pelo menos 300 ms; se não couber, devolva na hora. No fim: timeout vira 504; 503 vira 503 repassando o `Retry-After`; o resto (201, 422...) é repassado como veio.",
     "New case: now it's the orders service calling the payment partner, and this is the **only** layer that retries. Without `Idempotency-Key`, answer 428 in problem+json without calling. The budget is `min(x-prazo-ms, 3000)` (with no header, 3000), and each call gets in `prazoMs` only what's left. Make at most **one** retry, only for 503 or a timeout, with the **same** key: wait `Retry-After` (in seconds) or 200 ms with `esperar(ctx, ms)`, but only if at least 300 ms will still be left after waiting; if it doesn't fit, answer straight away. At the end: a timeout becomes 504; a 503 becomes a 503 passing on `Retry-After`; anything else (201, 422...) is passed on as it came."),
   _PAG11_INI,
   [{"nome": L("503 e depois aprovado: uma nova tentativa, mesma chave", "503 then approved: one retry, same key"),
     "dados": {"pagamentos": [{"ms": 400, "status": 503}, {"ms": 300, "status": 201, "corpo": {"id": "pag_88", "status": "aprovado"}}], "chamadas": [], "esperas": []},
     "passos": [_pag11({"Idempotency-Key": "pag-4512-1"}, {"status": 201, "campos": {"id": "pag_88"},
                  "dados": {"chamadas.length": 2, "chamadas.0.cabecalhos.idempotency-key": "pag-4512-1", "chamadas.1.cabecalhos.idempotency-key": "pag-4512-1", "chamadas.1.prazoMs": 2400, "esperas": [200]}})]},
    {"nome": L("422 não se repete", "A 422 isn't retried"),
     "dados": {"pagamentos": [{"ms": 120, "status": 422, "corpo": {"title": "valor_centavos precisa ser positivo", "status": 422}}], "chamadas": [], "esperas": []},
     "passos": [_pag11({"Idempotency-Key": "pag-4512-2"}, {"status": 422, "dados": {"chamadas.length": 1}})]},
    {"nome": L("Retry-After maior que o orçamento: devolve 503 sem esperar", "Retry-After bigger than the budget: return 503 without waiting"),
     "dados": {"pagamentos": [{"ms": 100, "status": 503, "cabecalhos": {"retry-after": "5"}}], "chamadas": [], "esperas": []},
     "passos": [_pag11({"Idempotency-Key": "pag-4512-3", "x-prazo-ms": "1500"}, {"status": 503, "cabecalhos": {"Retry-After": "5"}, "dados": {"chamadas.length": 1, "esperas.length": 0}})]},
    {"nome": L("A segunda tentativa só leva o que sobrou do prazo", "The second attempt only gets what's left of the deadline"),
     "dados": {"pagamentos": [{"ms": 700, "status": 503}, {"ms": 5000, "status": 201, "corpo": {"id": "pag_90"}}], "chamadas": [], "esperas": []},
     "passos": [_pag11({"Idempotency-Key": "pag-4512-4", "x-prazo-ms": "2000"}, {"status": 504, "dados": {"chamadas.length": 2, "chamadas.1.prazoMs": 1100, "esperas": [200]}})]},
    {"nome": L("Sem Idempotency-Key: 428 antes de cobrar", "No Idempotency-Key: 428 before charging"),
     "dados": {"pagamentos": [], "chamadas": [], "esperas": []},
     "passos": [_pag11({}, {"status": 428, "cabecalhos": {"Content-Type": "application/problem+json"}, "dados": {"chamadas.length": 0}})]}],
   _PAG11_SOL,
   L("Cada regra fecha um incidente conhecido. Sem chave, a nova tentativa pode cobrar duas vezes: 428 (RFC 6585) obriga o cliente a mandar uma antes de qualquer cobrança. A chave é a do cliente, repetida igual na segunda tentativa; gerar uma nova por tentativa anula a idempotência. 422 é erro de dados e falha igual na próxima vez. Um Retry-After de 5 s num orçamento de 1,5 s não cabe: esperar só faz o usuário receber o 504 mais tarde, então o 503 sobe com o Retry-After para quem tem mais tempo decidir. E a segunda tentativa recebe 2000 − 700 − 200 = 1100 ms, não o orçamento inteiro de novo.",
     "Each rule closes a known incident. Without a key, the retry can charge twice: 428 (RFC 6585) forces the client to send one before any charge. The key is the client's, repeated unchanged on the second attempt; generating a new one per attempt cancels idempotency. A 422 is a data error and will fail the same way next time. A 5 s Retry-After in a 1.5 s budget doesn't fit: waiting only means the user gets the 504 later, so the 503 goes up with its Retry-After for whoever has more time to decide. And the second attempt gets 2000 − 700 − 200 = 1100 ms, not the whole budget again."),
   [L("Escreva um laço de no máximo 2 tentativas com uma variável `gasto`. O que precisa ser verdade para fazer a segunda?", "Write a loop of at most 2 attempts with a `gasto` variable. What has to be true to make the second?"),
    L("Transitório (`r.erro === \"timeout\" || r.status === 503`) e `gasto + espera + 300 <= orcamento`; a chamada leva `prazoMs: orcamento - gasto` e `{ \"idempotency-key\": chave }`.", "Transient (`r.erro === \"timeout\" || r.status === 503`) and `gasto + espera + 300 <= orcamento`; the call carries `prazoMs: orcamento - gasto` and `{ \"idempotency-key\": chave }`.")]),
  L("**Prazo** que só diminui, **trace** que continua, **disjuntor** que para de chamar, e resposta degradada que **não mente**.", "A **deadline** that only shrinks, a **trace** that carries on, a **breaker** that stops calling, and a degraded response that **doesn't lie**."),
  [escolha(L("O portão manda `x-prazo-ms: 1500` e o serviço gasta 100 ms antes de chamar o estoque. Qual prazo vai para o estoque?", "The gate sends `x-prazo-ms: 1500` and the service spends 100 ms before calling inventory. What deadline goes to inventory?"),
     [(L("1.400 ms", "1,400 ms"), True, L("Isso: o que sobrou do orçamento.", "Right: what's left of the budget.")),
      (L("1.500 ms", "1,500 ms"), False, L("Ignora os 100 ms já gastos.", "It ignores the 100 ms already spent.")),
      (L("2.000 ms, o teto do serviço", "2,000 ms, the service's ceiling"), False, L("O teto só corta para baixo, nunca aumenta o prazo do cliente.", "The ceiling only cuts down, it never extends the client's deadline."))],
     L("Prazo repassado = orçamento recebido (com teto) − o que já foi gasto.", "Deadline passed on = received budget (with a ceiling) − what's already been spent."), [L("O orçamento é do pedido inteiro.", "The budget belongs to the whole request."), L("1.500 − 100.", "1,500 − 100.")])],
  resumo=L("A chamada ao estoque não tem prazo, o trace se perde entre serviços e, quando o estoque cai, todo pedido continua batendo nele.", "The inventory call has no deadline, the trace gets lost between services and, when inventory goes down, every request keeps hitting it."),
  oficina=True))

# ======================= Mundo 12 · Delivery =======================
M.append(missao("m12a", 12, L("Mudar sem quebrar quem já integrou", "Changing without breaking who's integrated"), "tico",
  L("O Tico preparou a próxima versão de `GET /pedidos/{id}`: renomeou `nome` para `nome_completo`, mudou `valor` de reais (12.5) para centavos (1250), tornou `endereco_entrega` obrigatório no POST e acrescentou o status `em_quarentena`. “É só atualizar a documentação e mandar um e-mail”, ele diz. Há 63 colônias integradas com a versão atual, e três delas usam clientes gerados automaticamente a partir do OpenAPI.",
    "Tico has prepared the next version of `GET /pedidos/{id}`: renamed `nome` to `nome_completo`, changed `valor` from reais (12.5) to cents (1250), made `endereco_entrega` mandatory on POST and added the `em_quarentena` status. “We just update the docs and send an email,” he says. There are 63 colonies integrated with the current version, and three of them use clients generated automatically from the OpenAPI document."),
  L("Uma mudança é **incompatível** quando um cliente que funcionava deixa de funcionar sem ter mudado nada: remover ou renomear campo, mudar tipo ou formato, tornar obrigatório um campo de entrada, apertar validação, mudar o significado de um valor, ou mandar um valor novo de enum para quem trata a lista como fechada. Acrescentar campo na resposta ou parâmetro opcional na entrada costuma ser compatível, desde que os clientes ignorem o que não conhecem. Documentação útil é **OpenAPI** com exemplos reais, todos os erros (em problem+json), autenticação, limites de taxa e um **changelog** datado. Para aposentar algo, avise na própria resposta: **Deprecation** (RFC 9745) diz desde quando está obsoleto, **Sunset** (RFC 8594) diz quando vai parar, e um Link aponta o guia de migração.",
    "A change is **breaking** when a client that worked stops working without having changed anything: removing or renaming a field, changing a type or format, making an input field mandatory, tightening validation, changing what a value means, or sending a new enum value to clients that treat the list as closed. Adding a response field or an optional input parameter is usually compatible, as long as clients ignore what they don't recognise. Useful documentation is **OpenAPI** with real examples, every error (as problem+json), authentication, rate limits and a dated **changelog**. To retire something, say so in the response itself: **Deprecation** (RFC 9745) says since when it's deprecated, **Sunset** (RFC 8594) says when it will stop, and a Link points to the migration guide."),
  [termo(L("Mudança incompatível", "Breaking change"), L("A que faz um cliente parar de funcionar sem que ele tenha mudado nada.", "One that makes a client stop working without it having changed anything.")),
   termo(L("Changelog", "Changelog"), L("Registro datado do que mudou, do que quebra e de como migrar.", "A dated record of what changed, what breaks and how to migrate.")),
   termo(L("Deprecation", "Deprecation"), L("Cabeçalho (RFC 9745) com a data em que o recurso passou a ser obsoleto, no formato `@<segundos Unix>`.", "Header (RFC 9745) carrying the date the resource became deprecated, in the `@<Unix seconds>` format.")),
   termo(L("Sunset", "Sunset"), L("Cabeçalho (RFC 8594) com a data HTTP em que o recurso deve deixar de responder.", "Header (RFC 8594) with the HTTP date on which the resource is expected to stop responding."))],
  [classificar(L("Para um cliente que já integrou e não vai mudar nada, o que quebra?", "For a client that has already integrated and won't change anything, what breaks?"),
     [("quebra", L("Quebra", "Breaks")), ("ok", L("Não quebra", "Doesn't break"))],
     [(L("Renomear `nome` para `nome_completo`", "Rename `nome` to `nome_completo`"), "quebra"),
      (L("Mudar `valor` de 12.5 (reais) para 1250 (centavos)", "Change `valor` from 12.5 (reais) to 1250 (cents)"), "quebra"),
      (L("Tornar `endereco_entrega` obrigatório no POST", "Make `endereco_entrega` mandatory on POST"), "quebra"),
      (L("Mandar `em_quarentena` para cliente com enum fechado", "Send `em_quarentena` to a client with a closed enum"), "quebra"),
      (L("Acrescentar `prazo_estimado` na resposta", "Add `prazo_estimado` to the response"), "ok"),
      (L("Aceitar o parâmetro opcional `?ordem=` na listagem", "Accept the optional `?ordem=` parameter on the listing"), "ok"),
      (L("Subir o máximo por página de 100 para 500", "Raise the page maximum from 100 to 500"), "ok")],
     L("Quebra tudo que exige reação de quem não mudou: campo sumiu, tipo ou unidade mudou, entrada ficou mais exigente, valor de enum desconhecido para quem não tem caso padrão. Acrescentar na resposta, aceitar algo opcional e afrouxar um limite não pedem nada do cliente que já funciona.", "Anything that demands a reaction from someone who didn't change is breaking: a field disappeared, a type or unit changed, input got stricter, an enum value is unknown to someone with no default case. Adding to the response, accepting something optional and loosening a limit ask nothing of a client that already works."),
     [L("O cliente antigo precisa mudar código para continuar funcionando?", "Does the old client need to change code to keep working?"), L("Afrouxar e acrescentar costuma ser seguro; tirar, renomear e apertar, não.", "Loosening and adding is usually safe; removing, renaming and tightening isn't.")]),
   escolha(L("Das mudanças do Tico, qual é a mais perigosa?", "Of Tico's changes, which is the most dangerous?"),
     [(L("Renomear `nome`, porque quebra quase todos os clientes", "Renaming `nome`, because it breaks nearly every client"), False, L("Quebra muitos, mas de forma barulhenta: campo ausente aparece no primeiro teste.", "It breaks many, but loudly: a missing field shows up in the first test.")),
      (L("Reais para centavos, porque nada dá erro", "Reais to cents, because nothing throws an error"), True, L("Isso: continua sendo um número, todo cliente aceita, e um pedido de 12,50 passa a valer 1.250 na conta de alguém.", "Yes: it's still a number, every client accepts it, and a 12.50 order becomes 1,250 in someone's books.")),
      (L("O novo status, porque clientes gerados vão travar", "The new status, because generated clients will crash"), False, L("Pode travar, mas também é barulhento: a exceção aparece no log do cliente.", "It may crash, but it's loud too: the exception shows up in the client's log."))],
     L("Quebra barulhenta é ruim; **quebra silenciosa** é pior. Mudar o significado sem mudar o tipo passa por toda validação e corrompe dados até alguém notar. Se a unidade precisa mudar, crie um campo novo (`valor_centavos`) e mantenha o antigo.", "A loud break is bad; a **silent break** is worse. Changing meaning without changing type gets past every validation and corrupts data until someone notices. If the unit has to change, create a new field (`valor_centavos`) and keep the old one."),
     [L("Qual mudança passa por todas as validações do cliente?", "Which change gets past all the client's validations?"), L("O tipo continua number; só o sentido mudou.", "The type is still number; only the meaning changed.")]),
   multipla(L("O que faz um documento OpenAPI realmente útil para quem vai integrar?", "What makes an OpenAPI document genuinely useful for someone integrating?"),
     [(L("Exemplos reais de pedido e de resposta em cada operação", "Real request and response examples for each operation"), True),
      (L("Todos os erros possíveis, com o corpo problem+json de cada um", "Every possible error, with each one's problem+json body"), True),
      (L("Como autenticar e quais escopos cada operação exige", "How to authenticate and which scopes each operation needs"), True),
      (L("Limites de taxa e o que vem num 429 (Retry-After)", "Rate limits and what a 429 contains (Retry-After)"), True),
      (L("Tipos `object` sem propriedades, para ganhar flexibilidade", "`object` types with no properties, for flexibility"), False),
      (L("A lista das classes internas que implementam cada rota", "The list of internal classes implementing each route"), False)],
     L("Documentação boa responde o que a pessoa vai perguntar às 23h: como autentico, como é um pedido válido, o que volta quando dá errado e quanto posso chamar. `object` sem propriedades não documenta nada e gera clientes inúteis; classes internas são detalhe que muda sem avisar.", "Good docs answer what someone will ask at 23:00: how do I authenticate, what does a valid request look like, what comes back when it goes wrong and how often can I call. `object` with no properties documents nothing and generates useless clients; internal classes are a detail that changes without notice."),
     [L("O que o parceiro precisa saber para integrar sem abrir chamado?", "What does the partner need to know to integrate without opening a ticket?"), L("Duas opções descrevem o servidor por dentro ou não descrevem nada.", "Two options describe the server's insides or describe nothing.")]),
   escolha(L("A Atlas vai versionar por cabeçalho (`Atlas-Versao: 2026-11-01`), como Stripe e GitHub fazem com datas, em vez de `/v2/` na URL. As listagens ficam em cache na CDN. O que é indispensável?", "Atlas will version by header (`Atlas-Versao: 2026-11-01`), as Stripe and GitHub do with dates, instead of `/v2/` in the URL. Listings are cached at the CDN. What is essential?"),
     [(L("Nada: a CDN já separa as respostas por cabeçalho", "Nothing: the CDN already splits responses by header"), False, L("Por padrão, a chave de cache é método e URL; sem aviso, uma versão é servida para a outra.", "By default, the cache key is method and URL; without telling it, one version gets served for the other.")),
      (L("Cache-Control: no-store em todas as respostas", "Cache-Control: no-store on every response"), False, L("Resolve a mistura jogando fora todo o ganho da CDN.", "It solves the mix-up by throwing away all of the CDN's gain.")),
      (L("Responder com Vary: Atlas-Versao", "Respond with Vary: Atlas-Versao"), True, L("Isso: o Vary põe o cabeçalho na chave do cache, e cada versão fica guardada separada (RFC 9111).", "Yes: Vary puts the header into the cache key, so each version is stored separately (RFC 9111)."))],
     L("Versão na URL é visível, fácil de testar com curl, de rotear e de cachear. Versão em cabeçalho mantém as URLs estáveis e permite fixar uma versão por conta, mas exige `Vary`, aparece menos nos logs e confunde quem testa no navegador. Nenhuma é a certa sempre; cada uma tem um preço que precisa ser pago.", "A version in the URL is visible and easy to test with curl, route and cache. A version in a header keeps URLs stable and lets you pin a version per account, but needs `Vary`, shows up less in logs and confuses people testing in a browser. Neither is always right; each has a price that has to be paid."),
     [L("Qual é a chave padrão que a CDN usa para guardar uma resposta?", "What's the default key the CDN uses to store a response?"), L("Existe um cabeçalho de resposta que acrescenta cabeçalhos do pedido a essa chave.", "There's a response header that adds request headers to that key.")]),
   escolha(L("A versão atual vai ser aposentada. Obsoleta desde 1º/12/2026, deixa de responder em 30/06/2027. Quais cabeçalhos estão corretos?", "The current version is being retired. Deprecated since 1 Dec 2026, it stops responding on 30 Jun 2027. Which headers are correct?"),
     [(L("Deprecation: @1796083200 · Sunset: Wed, 30 Jun 2027 23:59:59 GMT · Link rel=\"deprecation\"", "Deprecation: @1796083200 · Sunset: Wed, 30 Jun 2027 23:59:59 GMT · Link rel=\"deprecation\""), True, L("Isso: Deprecation usa data estruturada (`@` + segundos Unix), Sunset usa data HTTP, e o Link leva ao guia.", "Right: Deprecation uses a structured date (`@` + Unix seconds), Sunset uses an HTTP date, and the Link leads to the guide.")),
      (L("Deprecation: Tue, 01 Dec 2026 00:00:00 GMT · Sunset: Wed, 30 Jun 2027 23:59:59 GMT · Link rel=\"deprecation\"", "Deprecation: Tue, 01 Dec 2026 00:00:00 GMT · Sunset: Wed, 30 Jun 2027 23:59:59 GMT · Link rel=\"deprecation\""), False, L("A RFC 9745 define Deprecation como data de structured field (`@` + segundos Unix), não como data HTTP. Rascunhos antigos ainda aceitavam `true`, o que também não vale mais.", "RFC 9745 defines Deprecation as a structured field date (`@` + Unix seconds), not an HTTP date. Old drafts also accepted `true`, which no longer holds either.")),
      (L("Deprecation: @1796083200 · Sunset: @1814399999 · Link rel=\"deprecation\"", "Deprecation: @1796083200 · Sunset: @1814399999 · Link rel=\"deprecation\""), False, L("Sunset é mais antigo (RFC 8594) e usa data HTTP, não o formato `@` das structured fields.", "Sunset is older (RFC 8594) and uses an HTTP date, not the structured fields `@` format."))],
     L("Os dois cabeçalhos se complementam: **Deprecation** (RFC 9745) diz desde quando, como data de structured field (`@1796083200` é 1º/12/2026 00:00 UTC); **Sunset** (RFC 8594) diz até quando, como data HTTP. O `Link` com `rel=\"deprecation\"` aponta a documentação. A data de Sunset não deve ser anterior à de Deprecation.", "The two headers complement each other: **Deprecation** (RFC 9745) says since when, as a structured field date (`@1796083200` is 1 Dec 2026 00:00 UTC); **Sunset** (RFC 8594) says until when, as an HTTP date. The `Link` with `rel=\"deprecation\"` points to the documentation. The Sunset date shouldn't be earlier than the Deprecation date."),
     [L("Os dois cabeçalhos vêm de RFCs de épocas diferentes. Usam o mesmo formato de data?", "The two headers come from RFCs of different eras. Do they use the same date format?"), L("Deprecation: `@` + segundos Unix. Sunset: data HTTP, como no Last-Modified.", "Deprecation: `@` + Unix seconds. Sunset: an HTTP date, as in Last-Modified.")]),
   bancada(L("Reconfigure a publicação das mudanças para que as 63 colônias continuem funcionando e fiquem sabendo do que vem.", "Reconfigure how the changes ship so the 63 colonies keep working and find out what's coming."),
     [("nome", L("Campo nome", "nome field"), [("renomear", L("renomear para nome_completo", "rename to nome_completo")), ("ambos", L("acrescentar nome_completo e manter nome", "add nome_completo and keep nome"))]),
      ("enum", L("Status em_quarentena", "em_quarentena status"), [("todos", L("mandar para todos os clientes", "send to every client")), ("versao", L("só para quem pede Atlas-Versao: 2026-11-01; os outros veem em_espera", "only to clients requesting Atlas-Versao: 2026-11-01; others see em_espera"))]),
      ("aviso", L("Aviso aos clientes da versão atual", "Notice to current-version clients"), [("nenhum", L("uma nota na página de novidades", "a note on the news page")), ("cabecalhos", L("Deprecation + Sunset (6 meses) + Link na resposta", "Deprecation + Sunset (6 months) + Link in the response")), ("410", L("desligar a versão atual hoje com 410 Gone", "switch off the current version today with 410 Gone"))])],
     {"nome": "renomear", "enum": "todos", "aviso": "nenhum"},
     [teste(L("App da Boreal (versão atual) imprime a etiqueta", "Boreal's app (current version) prints the label"), "GET /pedidos/4512\nAccept: application/json",
        [caso({"aviso": "410"}, "410 Gone\n← a integração da Boreal parou hoje, sem aviso prévio", False),
         caso({"nome": "renomear"}, '200 OK\n{"id": "4512", "nome_completo": "Ninho Leste", ...}\nBoreal: etiqueta impressa com o destinatário em branco', False),
         caso({}, '200 OK\n{"id": "4512", "nome": "Ninho Leste", "nome_completo": "Ninho Leste", ...}', True)]),
      teste(L("Cliente Java gerado do OpenAPI (enum fechado)", "Java client generated from OpenAPI (closed enum)"), "GET /pedidos/4600   # pedido em quarentena",
        [caso({"aviso": "410"}, "410 Gone", False),
         caso({"enum": "todos"}, '200 OK {"status": "em_quarentena"}\nIllegalArgumentException: No enum constant Status.EM_QUARENTENA\n← a fila de pedidos da Cupim parou às 10h14', False),
         caso({}, '200 OK {"status": "em_espera"}   (versão atual: o valor novo só aparece para quem pediu a nova)', True)]),
      teste(L("Monitor de depreciação da Cupim", "Cupim's deprecation monitor"), "GET /pedidos?pagina=1   # cliente que registra cabeçalhos de aviso",
        [caso({"aviso": "cabecalhos"}, "200 OK\nDeprecation: @1796083200\nSunset: Wed, 30 Jun 2027 23:59:59 GMT\nLink: <https://docs.atlas.col/migrar>; rel=\"deprecation\"\n← alerta aberto no time da Cupim", True),
         caso({"aviso": "410"}, "410 Gone, sem nenhum aviso antes", False),
         caso({}, L("200 OK, sem nenhum sinal na resposta. A Cupim não lê a página de novidades.", "200 OK, with no sign in the response. Cupim doesn't read the news page."), False)])],
     {"nome": "ambos", "enum": "versao", "aviso": "cabecalhos"},
     L("Renomear quebra quem lê `nome`; acrescentar o novo e manter o antigo não quebra ninguém. O valor novo de enum vai só para quem pediu a versão nova, e quem está na atual vê um valor que já conhece. Aviso que não está na resposta não chega a quem automatizou: Deprecation e Sunset chegam em toda chamada. E desligar hoje é a forma mais rápida de quebrar as 63 de uma vez.", "Renaming breaks whoever reads `nome`; adding the new one and keeping the old breaks nobody. The new enum value goes only to clients that asked for the new version, and those on the current one see a value they already know. A notice that isn't in the response never reaches people who automated: Deprecation and Sunset arrive on every call. And switching off today is the fastest way to break all 63 at once."),
     [L("Para cada campo, pergunte: um cliente que não mudou nada continua funcionando?", "For each field, ask: does a client that changed nothing keep working?"), L("Manter os dois nomes, o valor novo só na versão nova, e avisar na própria resposta.", "Keep both names, the new value only in the new version, and announce it in the response itself.")])],
  escolha(L("No gRPC interno, o Tico quer apagar o campo `int32 prioridade = 7;` do .proto e reaproveitar o número 7 para `string canal = 7;`. O que você diz?", "On the internal gRPC, Tico wants to delete the field `int32 prioridade = 7;` from the .proto and reuse number 7 for `string canal = 7;`. What do you say?"),
     [(L("Pode: o nome do campo é diferente", "Fine: the field name is different"), False, L("No fio, o Protobuf não manda nomes, manda números: o 7 antigo seria lido como o 7 novo.", "On the wire, Protobuf doesn't send names, it sends numbers: the old 7 would be read as the new 7.")),
      (L("Não: marque o 7 como reserved e use outro número", "No: mark 7 as reserved and use another number"), True, L("Isso: `reserved 7; reserved \"prioridade\";` impede que alguém reaproveite por engano.", "Right: `reserved 7; reserved \"prioridade\";` stops anyone reusing it by mistake.")),
      (L("Pode, se os dois serviços subirem no mesmo deploy", "Fine, if both services ship in the same deploy"), False, L("Deploy nunca é atômico: há réplicas antigas, mensagens em fila e dados gravados com o 7 antigo.", "Deploys are never atomic: there are old replicas, queued messages and stored data with the old 7."))],
     L("A mesma lei vale em qualquer interface: quem já fala o contrato antigo não pode ser surpreendido. No Protobuf, o número do campo é o contrato; remova o campo, reserve o número e o nome.", "The same law holds for any interface: anyone already speaking the old contract mustn't be surprised. In Protobuf, the field number is the contract; remove the field, reserve the number and the name."),
     [L("O que o Protobuf realmente manda no fio para identificar um campo?", "What does Protobuf actually send on the wire to identify a field?"), L("Existe uma palavra-chave para impedir o reuso de números e nomes.", "There's a keyword that prevents reusing numbers and names.")]),
  L("Se um cliente que não mudou nada pode quebrar, é incompatível: **acrescente**, avise **na resposta** e só remova **com prazo**.", "If a client that changed nothing can break, it's breaking: **add**, announce it **in the response** and only remove **with a deadline**."),
  [escolha(L("Qual destas mudanças é compatível para clientes que já integraram?", "Which of these changes is compatible for clients already integrated?"),
     [(L("Acrescentar um campo novo na resposta", "Adding a new field to the response"), True, L("Isso: quem não conhece, ignora.", "Right: whoever doesn't know it ignores it.")),
      (L("Tornar obrigatório um campo de entrada", "Making an input field mandatory"), False, L("Quem não manda passa a receber 422.", "Whoever doesn't send it starts getting 422.")),
      (L("Mudar o tipo de `id` de número para texto", "Changing `id`'s type from number to string"), False, L("Cliente tipado falha ao ler.", "A typed client fails to read it."))],
     L("Acrescentar na resposta é seguro; apertar a entrada e mudar tipo, não.", "Adding to the response is safe; tightening input and changing type isn't."), [L("O cliente antigo precisa mudar?", "Does the old client need to change?"), L("Ignorar o desconhecido é o costume.", "Ignoring the unknown is the norm.")])],
  resumo=L("A nova versão renomeia campos, muda a unidade do valor e traz um status novo para 63 colônias integradas.", "The new version renames fields, changes the value's unit and brings a new status to 63 integrated colonies.")))

M.append(missao("m12b", 12, L("Desligar a versão antiga sem desligar ninguém", "Switching off the old version without switching off anyone"), "ruth",
  L("A versão nova está pronta. O plano do Tico: implantar na sexta às 18h para todo mundo e desligar a antiga em 30 dias, como dizia o e-mail. A Dona Ruth abre o painel: a versão antiga ainda recebe 180 mil chamadas por dia, 71% delas da Colônia Cupim, que não respondeu o e-mail. Na semana passada, uma colônia nova testou com a chave de produção e criou 300 pedidos reais. “Já desliguei uma versão pelo calendário uma vez. Não faço de novo.”",
    "The new version is ready. Tico's plan: deploy on Friday at 18:00 for everyone and switch off the old one in 30 days, as the email said. Ruth opens the dashboard: the old version still gets 180 thousand calls a day, 71% of them from Cupim Colony, which never answered the email. Last week, a new colony tested with its production key and created 300 real orders. “I switched a version off by the calendar once. I'm not doing it again.”"),
  L("Integrar com outras colônias é um processo, não um evento. Antes: **sandbox** com dados falsos e **chaves de teste** separadas das de produção (como as `sk_test_` e `sk_live_` do Stripe), e **testes de contrato do consumidor** (por exemplo, com Pact) rodando no CI do provedor, para saber quem quebra antes de publicar. Durante: **rollout gradual** (canário), começando por uma fatia pequena e avançando só se erro e latência do canário ficarem perto da base; se não, volta. Depois: **medir quem ainda usa** a versão antiga por chave de API, avisar cada um diretamente, fazer desligamentos curtos e anunciados (**brownouts**) para encontrar quem ignorou os e-mails, e só desligar quando o uso cair abaixo de um limite combinado.",
    "Integrating with other colonies is a process, not an event. Before: a **sandbox** with fake data and **test keys** separate from production ones (like Stripe's `sk_test_` and `sk_live_`), and **consumer contract tests** (for example, with Pact) running in the provider's CI, so you know who breaks before releasing. During: a **gradual rollout** (canary), starting with a small slice and moving on only if the canary's errors and latency stay close to the baseline; otherwise, roll back. After: **measure who still uses** the old version per API key, contact each one directly, run short, announced switch-offs (**brownouts**) to flush out whoever ignored the emails, and only switch off when usage drops below an agreed threshold."),
  [termo(L("Sandbox", "Sandbox"), L("Ambiente isolado com dados falsos e chaves próprias, onde nada afeta produção.", "An isolated environment with fake data and its own keys, where nothing touches production.")),
   termo(L("Canário", "Canary"), L("Uma fatia pequena do tráfego que recebe a versão nova primeiro, comparada com a base.", "A small slice of traffic that gets the new version first, compared against the baseline.")),
   termo(L("Brownout", "Brownout"), L("Desligamento curto e anunciado da versão antiga, para quem ainda depende dela aparecer.", "A short, announced switch-off of the old version, so whoever still depends on it shows up."))],
  [escolha(L("A colônia nova testou com a chave de produção e criou 300 pedidos reais. O que evita a repetição?", "The new colony tested with its production key and created 300 real orders. What prevents a repeat?"),
     [(L("Uma chave de produção com limite de 10 pedidos por dia", "A production key limited to 10 orders a day"), False, L("Ainda são 10 pedidos reais por dia, e o limite atrapalha quando ela for para produção de verdade.", "That's still 10 real orders a day, and the limit gets in the way once it goes live for real.")),
      (L("Sandbox separado e chaves de teste com prefixo próprio", "A separate sandbox with prefixed test keys"), True, L("Isso: a chave de teste só funciona no sandbox, e o prefixo deixa claro no código e nos logs qual é qual.", "Yes: the test key only works in the sandbox, and the prefix makes it obvious in code and logs which is which.")),
      (L("Um campo `teste: true` no corpo, para filtrar depois", "A `teste: true` field in the body, to filter later"), False, L("Basta esquecer o campo uma vez para criar pedido real; e o filtro precisa existir em todo serviço.", "Forgetting the field once creates a real order; and the filter has to exist in every service."))],
     L("Teste precisa de **isolamento por construção**, não por disciplina: outro ambiente, outros dados, chaves que não funcionam em produção e um prefixo que se vê de longe. O sandbox deve responder com os mesmos formatos e erros da produção, senão o teste não vale.", "Testing needs **isolation by construction**, not by discipline: another environment, other data, keys that don't work in production and a prefix you can spot from afar. The sandbox should answer with the same formats and errors as production, or the test is worthless."),
     [L("A proteção depende de alguém lembrar de algo?", "Does the protection depend on someone remembering something?"), L("Chave de teste que nem funciona em produção.", "A test key that doesn't even work in production.")]),
   escolha(L("Nos testes de contrato do consumidor, quem escreve o contrato e quem o roda?", "In consumer contract testing, who writes the contract and who runs it?"),
     [(L("O consumidor escreve o que usa; o provedor roda tudo no CI", "The consumer writes what it uses; the provider runs it all in CI"), True, L("Isso: o build do provedor falha se uma mudança quebrar algo que a Boreal ou a Cupim realmente usa.", "Yes: the provider's build fails if a change breaks something Boreal or Cupim actually uses.")),
      (L("O provedor gera do OpenAPI e manda para os consumidores", "The provider generates it from OpenAPI and sends it to consumers"), False, L("Isso descreve o que o provedor oferece, não o que cada cliente usa; não diz quem quebra.", "That describes what the provider offers, not what each client uses; it doesn't tell you who breaks.")),
      (L("Cada consumidor roda testes contra produção toda noite", "Each consumer runs tests against production every night"), False, L("Pega a quebra depois que ela já está em produção, e na casa do cliente.", "It catches the break after it's already in production, at the client's end."))],
     L("O valor do contrato do consumidor é inverter a pergunta: em vez de “o que eu ofereço?”, “o que cada um usa de mim?”. O consumidor publica as expectativas (num broker, no caso do Pact) e o provedor verifica todas antes de cada deploy.", "The value of consumer contracts is flipping the question: instead of “what do I offer?”, “what does each client use from me?”. The consumer publishes its expectations (to a broker, in Pact's case) and the provider verifies them all before each deploy."),
     [L("Quem sabe quais campos o app da Boreal lê de verdade?", "Who knows which fields Boreal's app really reads?"), L("O teste precisa falhar antes do deploy, no lado de quem muda.", "The test has to fail before deploy, on the side making the change.")]),
   numero(L("O portão recebe 40.000 requisições/min. O canário pega 5%. A taxa de erro do canário está em 1,8%, e a da base em 0,3%. Quantos erros a mais por minuto o canário está causando?", "The gate gets 40,000 requests/min. The canary takes 5%. The canary's error rate is 1.8%, and the baseline's is 0.3%. How many extra errors per minute is the canary causing?"),
     30, L("O canário recebe 5% de 40.000 = 2.000 req/min. A diferença de taxa é 1,8% − 0,3% = 1,5 ponto percentual. 2.000 × 0,015 = **30** erros a mais por minuto. Com 100% do tráfego, seriam 600 por minuto: é por isso que o canário existe.", "The canary gets 5% of 40,000 = 2,000 req/min. The rate difference is 1.8% − 0.3% = 1.5 percentage points. 2,000 × 0.015 = **30** extra errors per minute. At 100% of traffic, it'd be 600 per minute: that's why canaries exist."),
     [L("Primeiro, quantas requisições o canário recebe por minuto?", "First, how many requests does the canary get per minute?"), L("Multiplique por 1,5 ponto percentual, a diferença sobre a base.", "Multiply by 1.5 percentage points, the difference over the baseline.")],
     tolerancia=0.05, dica_erro=L("Use só o excesso sobre a base (1,5%), aplicado ao tráfego do canário.", "Use only the excess over the baseline (1.5%), applied to the canary's traffic.")),
   ordenar(L("A versão nova grava `valor_centavos`, e a antiga lê e grava `valor`. Durante o canário as duas ficam no ar, e o rollback precisa funcionar. Ponha a migração em ordem (expandir e contrair).", "The new version writes `valor_centavos`, and the old one reads and writes `valor`. During the canary both are live, and rollback has to work. Put the migration in order (expand and contract)."),
     [L("Adicionar a coluna `valor_centavos`, opcional, sem mexer em `valor`", "Add the `valor_centavos` column, optional, without touching `valor`"),
      L("Implantar código que grava nas duas colunas a cada escrita", "Deploy code that writes to both columns on every write"),
      L("Preencher `valor_centavos` nos pedidos antigos, em lotes", "Backfill `valor_centavos` on old orders, in batches"),
      L("Passar as leituras para `valor_centavos`", "Switch reads over to `valor_centavos`"),
      L("Parar de gravar em `valor`", "Stop writing to `valor`"),
      L("Remover a coluna `valor` depois do Sunset da versão antiga", "Drop the `valor` column after the old version's Sunset")],
     L("Enquanto houver código antigo no ar (réplicas, canário, rollback possível), o esquema precisa servir às duas versões. Por isso primeiro se **expande** (coluna nova ao lado, gravação dupla, preenchimento, leitura nova) e só depois se **contrai** (parar de gravar e remover). Apagar ou renomear a coluna no mesmo deploy da versão nova faz o rollback de 6 minutos cair num banco que a versão antiga não entende.", "As long as old code is live (replicas, the canary, a possible rollback), the schema must serve both versions. So you first **expand** (new column alongside, dual writes, backfill, new reads) and only then **contract** (stop writing and drop). Removing or renaming the column in the same deploy as the new version drops the 6-minute rollback onto a database the old version doesn't understand."),
     [L("Em que momento a versão antiga deixa de precisar de `valor`?", "At what point does the old version stop needing `valor`?"), L("Primeiro tudo o que acrescenta, depois tudo o que tira.", "First everything that adds, then everything that removes.")]),
   numero(L("O tráfego total é de 2,4 milhões de chamadas por dia, e a versão antiga recebe 180 mil, das quais 127.800 são da Cupim. Se a Cupim migrar, que porcentagem do total a versão antiga ainda vai ter?", "Total traffic is 2.4 million calls a day, and the old version gets 180 thousand, of which 127,800 come from Cupim. If Cupim migrates, what percentage of the total will the old version still have?"),
     2.175, L("180.000 − 127.800 = 52.200 chamadas. 52.200 ÷ 2.400.000 = **≈ 2,2%**. Mesmo sem a Cupim, ainda passa do limite combinado de 1%: Boreal e Brejo também precisam de contato direto antes de qualquer data final.", "180,000 − 127,800 = 52,200 calls. 52,200 ÷ 2,400,000 = **≈ 2.2%**. Even without Cupim, it's still above the agreed 1% threshold: Boreal and Brejo also need direct contact before any final date."),
     [L("Quanto sobra na versão antiga sem a Cupim?", "How much is left on the old version without Cupim?"), L("52.200 dividido pelo total de 2,4 milhões, vezes 100.", "52,200 divided by the 2.4 million total, times 100.")],
     contexto=tabela([L("Chave de API", "API key"), L("Chamadas/dia na versão antiga", "Old-version calls/day")],
       [["cupim-prod", "127.800"], ["boreal-prod", "30.600"], ["brejo-prod", "18.000"], [L("outras 9 chaves", "9 other keys"), "3.600"]]),
     unidade="%", tolerancia=0.05, dica_erro=L("Divida pelo total da API (2,4 milhões), não pelo total da versão antiga.", "Divide by the API's total (2.4 million), not by the old version's total.")),
   ordenar(L("Ponha em ordem o plano de desligamento da versão antiga.", "Put the plan for switching off the old version in order."),
     [L("Publicar a versão nova, o changelog e o guia; a antiga passa a mandar Deprecation e Sunset", "Release the new version, the changelog and the guide; the old one starts sending Deprecation and Sunset"),
      L("Medir o uso da antiga por chave de API e falar com cada colônia diretamente", "Measure old-version usage per API key and talk to each colony directly"),
      L("Brownouts anunciados: a antiga devolve 410 por 1 hora em datas marcadas", "Announced brownouts: the old one returns 410 for 1 hour on set dates"),
      L("Uso abaixo do limite combinado: confirmar a data final com quem resta", "Usage below the agreed threshold: confirm the final date with whoever remains"),
      L("Desligar com 410 Gone e link para a migração; acompanhar erros por uma semana", "Switch off with 410 Gone and a migration link; watch errors for a week")],
     L("Primeiro, avisar de um jeito que chega à máquina (cabeçalhos) e às pessoas (contato direto). Depois, medir. Os brownouts fazem aparecer quem não lê e-mail, com hora marcada e reversível. A data final vem do uso medido, e o 410 com link explica o que aconteceu a quem ainda bater lá.", "First, announce in a way that reaches machines (headers) and people (direct contact). Then measure. Brownouts flush out whoever doesn't read email, at a set time and reversibly. The final date comes from measured usage, and the 410 with a link explains what happened to anyone who still calls."),
     [L("O que precisa existir antes de medir quem migrou?", "What has to exist before you can measure who migrated?"), L("O brownout vem antes da data final, nunca depois.", "The brownout comes before the final date, never after.")]),
   bancada(L("Reconfigure o plano do Tico: soltar a versão nova e desligar a antiga sem incidente com parceiro.", "Reconfigure Tico's plan: ship the new version and switch off the old one without a partner incident."),
     [("fatia", L("Implantação da versão nova", "New version rollout"), [("tudo", L("100% na sexta às 18h", "100% on Friday at 18:00")), ("canario", L("canário 5% → 25% → 100%", "canary 5% → 25% → 100%"))]),
      ("avanco", L("Critério para avançar", "Criterion to move on"), [("tempo", L("passou 1 h sem ninguém reclamar", "1 h passed with no complaints")), ("metrica", L("5xx e p99 do canário perto da base (+0,5 p.p. / +20%); senão, volta", "canary 5xx and p99 close to baseline (+0.5 pp / +20%); otherwise, roll back"))]),
      ("antiga", L("Desligar a versão antiga", "Switch off the old version"), [("data", L("na data do e-mail (30 dias)", "on the email's date (30 days)")), ("uso", L("quando o uso por chave cair abaixo de 1% e cada colônia confirmar", "when per-key usage drops below 1% and each colony confirms"))]),
      ("esquema", L("Migração do banco (valor → valor_centavos)", "Database migration (valor → valor_centavos)"), [("trocar", L("renomear valor para valor_centavos no deploy", "rename valor to valor_centavos on deploy")), ("expandir", L("expandir: valor_centavos ao lado de valor, gravando nas duas", "expand: valor_centavos alongside valor, writing to both"))])],
     {"fatia": "tudo", "avanco": "tempo", "antiga": "data", "esquema": "trocar"},
     [teste(L("Bug: 500 em pedidos com mais de 50 itens (2% do tráfego)", "Bug: 500 on orders with more than 50 items (2% of traffic)"), "POST /pedidos  {\"itens\": [ ... 63 itens ... ]}\n40.000 req/min no portão",
        [caso({"fatia": "tudo"}, L("500 para 2% de todos os pedidos a partir das 18h. Alguém percebe às 22h: cerca de 192 mil pedidos falharam.", "500 for 2% of all orders from 18:00. Someone notices at 22:00: about 192 thousand orders failed."), False),
         caso({"avanco": "tempo"}, L("Ninguém reclamou em 1 h, então o canário foi para 25%. O 5xx dele estava em 2,3% desde as 18h05.", "Nobody complained within 1 h, so the canary moved to 25%. Its 5xx had been at 2.3% since 18:05."), False),
         caso({"esquema": "trocar"}, L("5xx do canário 2,3%: volta automática em 6 min. Mas a versão antiga procura a coluna valor, que a migração já renomeou: 500 em 100% dos pedidos até alguém restaurar o banco.", "Canary 5xx 2.3%: automatic rollback in 6 min. But the old version looks for the valor column, which the migration already renamed: 500 on 100% of orders until someone restores the database."), False),
         caso({}, L("5xx do canário 2,3% contra 0,3% da base: volta automática em 6 min, 240 pedidos afetados.", "Canary 5xx 2.3% against 0.3% baseline: automatic rollback in 6 min, 240 orders affected."), True)]),
      teste(L("Dia 30: a Cupim ainda faz 127.800 chamadas/dia na antiga", "Day 30: Cupim still makes 127,800 calls/day on the old one"), "GET /pedidos?pagina=1\nAuthorization: Bearer <chave cupim-prod>",
        [caso({"antiga": "data"}, "410 Gone\n← 127.800 chamadas/dia da Cupim recusadas · incidente sev1 com parceiro às 00h01", False),
         caso({}, L("200 OK + Deprecation/Sunset. Cupim contatada diretamente, brownout marcado; a data final foi remarcada com ela.", "200 OK + Deprecation/Sunset. Cupim contacted directly, brownout scheduled; the final date was rescheduled with them."), True)])],
     {"fatia": "canario", "avanco": "metrica", "antiga": "uso", "esquema": "expandir"},
     L("Com 100% de uma vez, o bug atinge todo mundo por horas: 40.000 × 2% × 240 min ≈ 192 mil pedidos. Canário que avança por tempo só troca o susto de lugar, porque “ninguém reclamou” não é métrica: o 5xx estava alto desde o começo. Com o critério de erro, a volta é automática em 6 min: 2.000 × 2% × 6 = 240 pedidos. E a volta só funciona se o banco servir às duas versões ao mesmo tempo: renomear a coluna no deploy faz o rollback cair num esquema que a versão antiga não conhece. A data do e-mail não sabe que a Cupim não migrou; o uso medido por chave sabe.", "At 100% in one go, the bug hits everyone for hours: 40,000 × 2% × 240 min ≈ 192 thousand orders. A canary that advances on time alone just moves the scare elsewhere, because “nobody complained” isn't a metric: the 5xx was high from the start. With the error criterion, rollback is automatic in 6 min: 2,000 × 2% × 6 = 240 orders. And rollback only works if the database serves both versions at once: renaming the column on deploy drops the rollback onto a schema the old version doesn't know. The email's date doesn't know Cupim hasn't migrated; usage measured per key does."),
     [L("Quem decide avançar ou voltar: o relógio ou uma métrica?", "Who decides to move on or roll back: the clock or a metric?"), L("Canário, critério de erro, esquema expandido e desligamento pelo uso medido.", "Canary, error criterion, expanded schema and switch-off by measured usage.")])],
  escolha(L("O painel de uso da versão antiga conta por IP de origem e mostra 14 IPs. O Tico quer mandar um e-mail para “as 14 colônias”. Qual é o problema?", "The old-version usage dashboard counts by source IP and shows 14 IPs. Tico wants to email “the 14 colonies”. What's the problem?"),
     [(L("Nenhum: cada IP é uma colônia, basta avisar as 14", "None: each IP is a colony, just notify all 14"), False, L("Colônias atrás de NAT ou na mesma nuvem dividem IP, e IPs mudam: a conta não bate com quem é.", "Colonies behind NAT or on the same cloud share IPs, and IPs change: the count doesn't match who's who.")),
      (L("Contar por User-Agent, que todo cliente manda certo", "Count by User-Agent, which every client sends correctly"), False, L("User-Agent é texto livre: muitos mandam o padrão da biblioteca, e nada impede de mentir.", "User-Agent is free text: many send the library default, and nothing stops them lying.")),
      (L("IP não identifica colônia; meça por chave de API", "An IP doesn't identify a colony; measure per API key"), True, L("Isso: a chave (ou client_id) está ligada a um contrato e a um contato responsável.", "Yes: the key (or client_id) is tied to a contract and to a responsible contact."))],
     L("Para desligar com segurança, você precisa saber **quem** está do outro lado e **como falar com essa pessoa**. Só a credencial dá isso: chave de API ou client_id, ligados a um contato. IP e User-Agent servem como pista, nunca como lista de quem avisar.", "To switch off safely, you need to know **who** is on the other end and **how to reach them**. Only the credential gives you that: API key or client_id, tied to a contact. IP and User-Agent are hints, never a list of whom to notify."),
     [L("O que, em cada chamada, está ligado a um contrato e a um contato?", "What, in each call, is tied to a contract and a contact?"), L("Duas colônias na mesma nuvem podem sair pelo mesmo IP.", "Two colonies on the same cloud can go out through the same IP.")]),
  L("Solte **aos poucos**, com métrica de erro decidindo, e desligue pelo **uso medido por chave**, não pelo calendário.", "Ship **gradually**, with an error metric deciding, and switch off by **usage measured per key**, not by the calendar."),
  [escolha(L("O canário está com 5xx bem acima da base há 10 minutos, e ninguém reclamou. O que fazer?", "The canary's 5xx has been well above baseline for 10 minutes, and nobody has complained. What do you do?"),
     [(L("Esperar a primeira reclamação para ter certeza", "Wait for the first complaint to be sure"), False, L("Reclamação chega tarde; a métrica já respondeu.", "Complaints arrive late; the metric has already answered.")),
      (L("Avançar para 25% e observar mais", "Move to 25% and keep watching"), False, L("Aumenta o estrago com a mesma evidência.", "It widens the damage on the same evidence.")),
      (L("Voltar o canário e investigar", "Roll the canary back and investigate"), True, L("Isso: a métrica decide, não o silêncio.", "Right: the metric decides, not the silence."))],
     L("Métrica acima da base: volta.", "Metric above baseline: roll back."), [L("Quem decide no canário?", "Who decides in a canary?"), L("Silêncio não é métrica.", "Silence isn't a metric.")])],
  resumo=L("O plano é soltar tudo na sexta e desligar a versão antiga pelo calendário, com a Cupim ainda fazendo 127.800 chamadas por dia nela.", "The plan is to ship everything on Friday and switch off the old version by the calendar, with Cupim still making 127,800 calls a day on it.")))

# ---------- m12c · Oficina: duas versões, aviso na resposta e desligamento ----------
_VERSOES12 = r"""const ANTIGA = "2025-06-01";
const NOVA = "2026-11-01";
const SUPORTADAS = [ANTIGA, NOVA];
const STATUS_ANTIGOS = ["recebido", "em_espera", "a_caminho", "entregue", "cancelado"];

function formaNova(p) {
  return { id: p.id, nome_completo: p.nome_completo, valor_centavos: p.valor_centavos, status: p.status };
}
function formaAntiga(p) {
  return {
    id: p.id,
    nome: p.nome_completo,          // o campo de sempre, intacto
    nome_completo: p.nome_completo, // o novo ao lado: acrescentar não quebra
    valor: p.valor_centavos / 100,  // reais, como sempre foi
    valor_centavos: p.valor_centavos,
    status: STATUS_ANTIGOS.includes(p.status) ? p.status : "em_espera",
  };
}
function problema(status, type, title, extra = {}, cabecalhos = {}) {
  return { status, cabecalhos: { "content-type": "application/problem+json", ...cabecalhos }, corpo: { type, title, status, ...extra } };
}
"""

_V12_INI = r"""// GET /pedidos/4512  ·  cabeçalho opcional: atlas-versao (2025-06-01 ou 2026-11-01; sem cabeçalho = 2025-06-01)
// No jardim, o pedido já está no formato novo: {id, nome_completo, valor_centavos, status}
function tratar(pedido, ctx) {
  const id = pedido.caminho.split("/")[2];
  const p = ctx.dados.pedidos[id];
  if (!p) return { status: 404, cabecalhos: { "content-type": "application/problem+json" }, corpo: { title: "Pedido não encontrado", status: 404 } };
  // TODO: o deploy de ontem passou a mandar o formato do jardim para todo mundo.
  //       Sirva cada versão no seu formato, recuse versão desconhecida e avise os caches com Vary.
  return { status: 200, cabecalhos: { "content-type": "application/json" }, corpo: p };
}
"""

_V12_SOL = _VERSOES12 + r"""
function tratar(pedido, ctx) {
  const versao = pedido.cabecalhos["atlas-versao"] ?? ANTIGA;
  if (!SUPORTADAS.includes(versao)) {
    return problema(400, "https://docs.atlas.col/erros/versao-desconhecida", "Versão desconhecida", { detail: `Atlas-Versao ${versao} não existe`, suportadas: SUPORTADAS });
  }
  const id = pedido.caminho.split("/")[2];
  const p = ctx.dados.pedidos[id];
  if (!p) return problema(404, "https://docs.atlas.col/erros/pedido-inexistente", "Pedido não encontrado");
  const corpo = versao === NOVA ? formaNova(p) : formaAntiga(p);
  return { status: 200, cabecalhos: { "content-type": "application/json", "atlas-versao": versao, vary: "Atlas-Versao" }, corpo };
}
"""

_SUNSET12_INI = _VERSOES12 + r"""
const DEPRECATION = "@1796083200"; // 2026-12-01T00:00:00Z
const SUNSET = "Wed, 30 Jun 2027 23:59:59 GMT";
const LINK_MIGRACAO = '<https://docs.atlas.col/migrar/2026-11-01>; rel="deprecation"';

function tratar(pedido, ctx) {
  const versao = pedido.cabecalhos["atlas-versao"] ?? ANTIGA;
  if (!SUPORTADAS.includes(versao)) {
    return problema(400, "https://docs.atlas.col/erros/versao-desconhecida", "Versão desconhecida", { suportadas: SUPORTADAS });
  }
  const id = pedido.caminho.split("/")[2];
  const p = ctx.dados.pedidos[id];
  if (!p) return problema(404, "https://docs.atlas.col/erros/pedido-inexistente", "Pedido não encontrado");
  const cabecalhos = { "content-type": "application/json", "atlas-versao": versao, vary: "Atlas-Versao" };
  // TODO: a versão antiga avisa em toda resposta (Deprecation, Sunset, Link)
  // TODO: depois do Sunset (ctx.agora()), a versão antiga responde 410 em problem+json apontando a migração
  return { status: 200, cabecalhos, corpo: versao === NOVA ? formaNova(p) : formaAntiga(p) };
}
"""

_SUNSET12_SOL = _VERSOES12 + r"""
const DEPRECATION = "@1796083200"; // 2026-12-01T00:00:00Z
const SUNSET = "Wed, 30 Jun 2027 23:59:59 GMT";
const SUNSET_MS = Date.parse(SUNSET);
const LINK_MIGRACAO = '<https://docs.atlas.col/migrar/2026-11-01>; rel="deprecation"';

function tratar(pedido, ctx) {
  const versao = pedido.cabecalhos["atlas-versao"] ?? ANTIGA;
  if (!SUPORTADAS.includes(versao)) {
    return problema(400, "https://docs.atlas.col/erros/versao-desconhecida", "Versão desconhecida", { suportadas: SUPORTADAS });
  }
  if (versao === ANTIGA && ctx.agora() > SUNSET_MS) {
    // sem cabeçalho também cai aqui: mandar a versão nova em silêncio seria trocar reais por centavos sem aviso
    return problema(410, "https://docs.atlas.col/erros/versao-desligada", "A versão 2025-06-01 foi desligada",
      { detail: "Envie Atlas-Versao: 2026-11-01. O guia de migração está no cabeçalho Link.", versao_atual: NOVA }, { link: LINK_MIGRACAO });
  }
  const id = pedido.caminho.split("/")[2];
  const p = ctx.dados.pedidos[id];
  if (!p) return problema(404, "https://docs.atlas.col/erros/pedido-inexistente", "Pedido não encontrado");
  const cabecalhos = { "content-type": "application/json", "atlas-versao": versao, vary: "Atlas-Versao" };
  if (versao === ANTIGA) Object.assign(cabecalhos, { deprecation: DEPRECATION, sunset: SUNSET, link: LINK_MIGRACAO });
  return { status: 200, cabecalhos, corpo: versao === NOVA ? formaNova(p) : formaAntiga(p) };
}
"""

_CONTAS12_BASE = _VERSOES12 + r"""
// ---- Telemetria (não mexa): o painel de migração lê ctx.dados.uso ----
function contarAntiga(ctx, chave) { ctx.dados.uso[chave] = (ctx.dados.uso[chave] || 0) + 1; }
"""

_CONTAS12_INI = _CONTAS12_BASE + r"""
// GET /pedidos/4512  ·  Authorization: Bearer <chave>  ·  atlas-versao opcional
// ctx.dados.contas[chave] = { versao } (versão fixada da conta)  ·  ctx.dados.brownouts = [[inicioMs, fimMs], ...]
function tratar(pedido, ctx) {
  const versao = pedido.cabecalhos["atlas-versao"] ?? ANTIGA; // TODO: sem cabeçalho, vale a versão fixada da conta
  // TODO: 401 para chave ausente ou desconhecida
  // TODO: contar cada chamada à versão antiga por chave (contarAntiga)
  // TODO: durante um brownout, a versão antiga responde 410
  const p = ctx.dados.pedidos[pedido.caminho.split("/")[2]];
  const corpo = versao === NOVA ? formaNova(p) : formaAntiga(p);
  return { status: 200, cabecalhos: { "content-type": "application/json", "atlas-versao": versao, vary: "Atlas-Versao" }, corpo };
}
"""

_CONTAS12_SOL = _CONTAS12_BASE + r"""
function tratar(pedido, ctx) {
  const auth = pedido.cabecalhos.authorization || "";
  const chave = auth.startsWith("Bearer ") ? auth.slice(7) : "";
  const conta = Object.hasOwn(ctx.dados.contas, chave) ? ctx.dados.contas[chave] : null;
  if (!conta) {
    return problema(401, "https://docs.atlas.col/erros/chave-invalida", "Chave de API ausente ou desconhecida", {}, { "www-authenticate": 'Bearer realm="atlas"' });
  }
  const versao = pedido.cabecalhos["atlas-versao"] ?? conta.versao; // cabeçalho vence a fixação da conta
  if (!SUPORTADAS.includes(versao)) return problema(400, "https://docs.atlas.col/erros/versao-desconhecida", "Versão desconhecida", { suportadas: SUPORTADAS });

  if (versao === ANTIGA) {
    contarAntiga(ctx, chave); // conta também a tentativa barrada: é ela que mostra quem ainda depende
    const agora = ctx.agora();
    if (ctx.dados.brownouts.some(([inicio, fim]) => agora >= inicio && agora < fim)) {
      return problema(410, "https://docs.atlas.col/erros/brownout", "Versão 2025-06-01 desligada temporariamente (brownout anunciado)",
        { detail: "Teste de desligamento. Migre para Atlas-Versao: 2026-11-01.", versao_atual: NOVA });
    }
  }
  const p = ctx.dados.pedidos[pedido.caminho.split("/")[2]];
  const corpo = versao === NOVA ? formaNova(p) : formaAntiga(p);
  return { status: 200, cabecalhos: { "content-type": "application/json", "atlas-versao": versao, vary: "Atlas-Versao" }, corpo };
}
"""

_PEDIDOS12 = {"4512": {"id": "4512", "nome_completo": "Ninho Leste", "valor_centavos": 1250, "status": "em_quarentena"},
              "4513": {"id": "4513", "nome_completo": "Câmara Funda", "valor_centavos": 1999, "status": "entregue"}}
_AGORA12 = 1797850800000  # relógio padrão dos testes: 2026-12-21 11:00 UTC
_ATE_SUNSET12 = 1814400000 - 1797850800  # segundos até 1 s depois do Sunset

def _dp12(**extra):
    return {"pedidos": {k: dict(v) for k, v in _PEDIDOS12.items()}, **extra}

def _get12(id_, cab=None, avancar=None, espera=None):
    return passo({"metodo": "GET", "rota": f"/pedidos/{id_}", "cabecalhos": cab or {}}, espera or {}, avancar=avancar)

def _dc12():
    return _dp12(contas={"cupim-prod": {"versao": "2025-06-01"}, "boreal-prod": {"versao": "2025-06-01"}, "brejo-prod": {"versao": "2026-11-01"}},
                 brownouts=[[_AGORA12 - 600000, _AGORA12 + 3600000]], uso={})

_LINK12 = '<https://docs.atlas.col/migrar/2026-11-01>; rel="deprecation"'
_SUNSET12 = "Wed, 30 Jun 2027 23:59:59 GMT"

M.append(missao("m12c", 12, L("Duas versões no mesmo balcão", "Two versions at the same counter"), "ada",
  L("Quarta, 09h20. O deploy de ontem à noite do `GET /pedidos/{id}` mandou o formato novo para todo mundo, e a etiqueta da Boreal saiu com o destinatário em branco. A Ada reverte e chama a pessoa que vai escrever o roteamento de versões: `Atlas-Versao: 2025-06-01` (a atual, que também vale para quem não manda cabeçalho) e `Atlas-Versao: 2026-11-01` (a nova). A antiga está obsoleta desde 1º/12/2026 e sai do ar em 30/06/2027 às 23h59min59s GMT. A Cupim, que responde por 71% do tráfego da antiga, só lê o que vem na resposta.",
    "Wednesday, 09:20. Last night's deploy of `GET /pedidos/{id}` sent the new format to everyone, and Boreal's label came out with a blank recipient. Ada rolls it back and calls over whoever will write the version routing: `Atlas-Versao: 2025-06-01` (the current one, which also applies to anyone sending no header) and `Atlas-Versao: 2026-11-01` (the new one). The old one has been deprecated since 1 Dec 2026 and goes offline on 30 Jun 2027 at 23:59:59 GMT. Cupim, which accounts for 71% of the old version's traffic, only reads what comes in the response."),
  L("Versionar é guardar o dado **uma vez**, no formato novo, e ter uma **camada de tradução** por versão na saída. A versão antiga continua exatamente como era (mesmos nomes, mesma unidade, só os valores de enum que ela conhece) e pode **ganhar campos novos ao lado**, o que ajuda quem vai migrar. A versão vem do cabeçalho; sem ele, vale a padrão, que **não pode mudar** em silêncio; versão desconhecida é 400 com a lista das suportadas; e `Vary` avisa os caches. Na versão antiga, toda resposta leva o aviso: `Deprecation` com `@` e segundos Unix (RFC 9745), `Sunset` com data HTTP (RFC 8594) e `Link` com `rel=\"deprecation\"` para o guia. Passada a data, a antiga responde **410 Gone** em problem+json apontando a migração, nunca a versão nova no lugar dela.",
    "Versioning means storing the data **once**, in the new format, and having a **translation layer** per version on the way out. The old version stays exactly as it was (same names, same unit, only the enum values it knows) and may **gain new fields alongside**, which helps whoever is migrating. The version comes from the header; without it, the default applies, and the default **mustn't change** silently; an unknown version is a 400 listing the supported ones; and `Vary` tells caches. On the old version, every response carries the notice: `Deprecation` with `@` and Unix seconds (RFC 9745), `Sunset` with an HTTP date (RFC 8594) and `Link` with `rel=\"deprecation\"` to the guide. Once the date has passed, the old version answers **410 Gone** in problem+json pointing to the migration, never the new version in its place."),
  [termo(L("Camada de tradução", "Translation layer"), L("A função que converte o dado guardado no formato de cada versão, só na saída.", "The function that converts the stored data into each version's format, on the way out only.")),
   termo(L("Versão padrão", "Default version"), L("A que vale quando o cliente não pede nenhuma; trocá-la é uma mudança incompatível para todos que não mandam o cabeçalho.", "The one that applies when the client asks for none; changing it is a breaking change for everyone who doesn't send the header.")),
   termo(L("410 Gone", "410 Gone"), L("O recurso existiu e foi retirado de propósito, sem endereço novo equivalente.", "The resource existed and was deliberately withdrawn, with no equivalent new address."))],
  [oficina(L("Escreva o roteamento de versões de `GET /pedidos/{id}`. No jardim o pedido está no formato novo. Versão nova (`2026-11-01`): `{id, nome_completo, valor_centavos, status}`. Versão antiga (`2025-06-01`, e também sem cabeçalho): `{id, nome, nome_completo, valor, valor_centavos, status}`, com `nome` igual a `nome_completo`, `valor` em reais e `status` limitado aos valores que ela conhece (`recebido`, `em_espera`, `a_caminho`, `entregue`, `cancelado`; qualquer outro vira `em_espera`). Responda com `Atlas-Versao` (a versão servida) e `Vary: Atlas-Versao`. Versão desconhecida: 400 em problem+json com `suportadas`.",
       "Write the version routing for `GET /pedidos/{id}`. In the garden, the order is in the new format. New version (`2026-11-01`): `{id, nome_completo, valor_centavos, status}`. Old version (`2025-06-01`, and also with no header): `{id, nome, nome_completo, valor, valor_centavos, status}`, with `nome` equal to `nome_completo`, `valor` in reais and `status` limited to the values it knows (`recebido`, `em_espera`, `a_caminho`, `entregue`, `cancelado`; anything else becomes `em_espera`). Respond with `Atlas-Versao` (the version served) and `Vary: Atlas-Versao`. Unknown version: a 400 in problem+json with `suportadas`."),
     _V12_INI,
     [{"nome": L("Sem cabeçalho: a versão antiga, intacta e com os campos novos ao lado", "No header: the old version, intact and with the new fields alongside"), "dados": _dp12(),
       "passos": [_get12("4512", espera={"status": 200, "cabecalhos": {"Vary": True, "Atlas-Versao": "2025-06-01"}, "campos": {"nome": "Ninho Leste", "valor": 12.5, "status": "em_espera"}, "tem": ["nome_completo", "valor_centavos"]})]},
      {"nome": L("Atlas-Versao: 2026-11-01 recebe o formato novo", "Atlas-Versao: 2026-11-01 gets the new format"), "dados": _dp12(),
       "passos": [_get12("4512", {"Atlas-Versao": "2026-11-01"}, espera={"status": 200, "cabecalhos": {"Atlas-Versao": "2026-11-01"}, "campos": {"valor_centavos": 1250, "status": "em_quarentena"}, "naoTem": ["valor", "nome"]})]},
      {"nome": L("Valor quebrado e status conhecido passam como são", "Odd amounts and known statuses pass through as they are"), "dados": _dp12(),
       "passos": [_get12("4513", espera={"status": 200, "campos": {"valor": 19.99, "status": "entregue", "nome": "Câmara Funda"}})]},
      {"nome": L("Versão que não existe: 400 com as suportadas", "A version that doesn't exist: 400 with the supported ones"), "dados": _dp12(),
       "passos": [_get12("4512", {"Atlas-Versao": "2026-13-01"}, espera={"status": 400, "cabecalhos": {"Content-Type": "application/problem+json"}, "campos": {"suportadas": ["2025-06-01", "2026-11-01"]}})]}],
     _V12_SOL,
     L("O dado mora num formato só; as versões são duas funções de saída. `formaAntiga` deriva `nome` de `nome_completo` e `valor` de `valor_centavos / 100`, e traduz `em_quarentena` para `em_espera`, um valor que o cliente Java com enum fechado conhece. Acrescentar `nome_completo` e `valor_centavos` à antiga não quebra ninguém e deixa a migração gradual: o cliente passa a ler os campos novos antes de trocar de versão. `Vary: Atlas-Versao` impede a CDN de servir uma versão para a outra, e o 400 com `suportadas` transforma um erro de digitação em algo que se corrige sem abrir chamado.",
       "The data lives in a single format; the versions are two output functions. `formaAntiga` derives `nome` from `nome_completo` and `valor` from `valor_centavos / 100`, and translates `em_quarentena` into `em_espera`, a value the Java client with a closed enum knows. Adding `nome_completo` and `valor_centavos` to the old version breaks nobody and makes migration gradual: the client starts reading the new fields before switching version. `Vary: Atlas-Versao` stops the CDN serving one version for the other, and the 400 with `suportadas` turns a typo into something fixed without opening a ticket."),
     [L("Em vez de um `if` por campo espalhado, dá para ter duas funções, `formaNova(p)` e `formaAntiga(p)`, e escolher uma pela versão?", "Instead of an `if` per field scattered around, can you have two functions, `formaNova(p)` and `formaAntiga(p)`, and pick one by version?"),
      L("`const versao = pedido.cabecalhos[\"atlas-versao\"] ?? \"2025-06-01\";` e, na antiga, `valor: p.valor_centavos / 100` e `status: CONHECIDOS.includes(p.status) ? p.status : \"em_espera\"`.", "`const versao = pedido.cabecalhos[\"atlas-versao\"] ?? \"2025-06-01\";` and, in the old one, `valor: p.valor_centavos / 100` and `status: CONHECIDOS.includes(p.status) ? p.status : \"em_espera\"`.")]),
   numero(L("O `Deprecation: @1796083200` corresponde a 01/12/2026 00:00:00 UTC. A versão `2026-11-01` também vai ser declarada obsoleta, a partir de 01/03/2027 00:00:00 UTC. Que número vai depois do `@`?", "`Deprecation: @1796083200` corresponds to 01 Dec 2026 00:00:00 UTC. Version `2026-11-01` will also be declared deprecated, from 01 Mar 2027 00:00:00 UTC. What number goes after the `@`?"),
     1803859200, L("De 1º/12 a 1º/03 são 31 (dezembro) + 31 (janeiro) + 28 (fevereiro de 2027, que não é bissexto) = 90 dias. 90 × 86.400 = 7.776.000 s. 1.796.083.200 + 7.776.000 = **1.803.859.200**. Errar um dia aqui manda um aviso com data errada para todos os clientes que automatizaram a leitura do cabeçalho.", "From 1 Dec to 1 Mar is 31 (December) + 31 (January) + 28 (February 2027, not a leap year) = 90 days. 90 × 86,400 = 7,776,000 s. 1,796,083,200 + 7,776,000 = **1,803,859,200**. Getting a day wrong here sends a notice with the wrong date to every client that automated reading the header."),
     [L("Quantos dias há entre as duas datas? E quantos segundos tem um dia?", "How many days are there between the two dates? And how many seconds in a day?"),
      L("31 + 31 + 28 dias, vezes 86.400, somado a 1.796.083.200.", "31 + 31 + 28 days, times 86,400, added to 1,796,083,200.")],
     tolerancia=0.5, dica_erro=L("Confira fevereiro: 2027 não é bissexto, são 28 dias.", "Check February: 2027 isn't a leap year, so it has 28 days.")),
   escolha(L("Passado o Sunset, o Tico sugere: “Em vez de 410, a versão antiga podia responder 301 para a mesma URL com `Atlas-Versao: 2026-11-01`, aí ninguém fica sem resposta.” O que você responde?", "After the Sunset, Tico suggests: “Instead of a 410, the old version could answer 301 to the same URL with `Atlas-Versao: 2026-11-01`, so nobody is left without an answer.” What do you reply?"),
     [(L("Boa ideia: o cliente segue o redirecionamento sozinho", "Good idea: the client follows the redirect by itself"), False, L("Um redirecionamento não muda o cabeçalho do pedido, e se mudasse o cliente receberia centavos onde espera reais: quebra silenciosa.", "A redirect doesn't change the request header, and if it did the client would get cents where it expects reais: a silent break.")),
      (L("404, já que a versão antiga não existe mais", "A 404, since the old version no longer exists"), False, L("404 diz que o pedido 4512 não existe; a Cupim vai investigar os ids em vez da versão.", "A 404 says order 4512 doesn't exist; Cupim will investigate the ids instead of the version.")),
      (L("410 em problem+json, com o caminho da migração", "A 410 in problem+json, with the way to migrate"), True, L("Isso: falha barulhenta e explicada. O cliente sabe o que aconteceu e o que fazer.", "Right: a loud, explained failure. The client knows what happened and what to do."))],
     L("Depois do Sunset, a pior saída é qualquer uma que pareça funcionar. Mandar o formato novo para quem espera o antigo é o caso dos centavos lidos como reais. 404 aponta para o lugar errado. **410 Gone** diz que existiu e foi retirado de propósito, e o corpo problem+json com `type`, `detail` e o Link do guia diz como sair dali.", "After the Sunset, the worst way out is any that looks like it works. Sending the new format to someone expecting the old one is the cents-read-as-reais case. A 404 points at the wrong place. **410 Gone** says it existed and was deliberately withdrawn, and the problem+json body with `type`, `detail` and the guide's Link says how to get out of there."),
     [L("Qual resposta faz o cliente perceber na hora, e saber o que fazer?", "Which response makes the client notice straight away, and know what to do?"), L("Lembre da quebra silenciosa da unidade do valor.", "Remember the silent break of the value's unit.")]),
   oficina(L("Agora o aviso e o desligamento. Na versão antiga (pedida ou padrão), toda resposta 200 leva `Deprecation: @1796083200`, `Sunset: Wed, 30 Jun 2027 23:59:59 GMT` e `Link: <https://docs.atlas.col/migrar/2026-11-01>; rel=\"deprecation\"`, exatamente assim; a nova não leva nenhum dos três. Depois do instante do Sunset (`ctx.agora()` em ms), a versão antiga responde 410 em problem+json, com `type`, o mesmo `Link` e nada do formato novo. Quem não manda cabeçalho continua na antiga: depois do Sunset, recebe 410 também.",
       "Now the notice and the switch-off. On the old version (requested or default), every 200 response carries `Deprecation: @1796083200`, `Sunset: Wed, 30 Jun 2027 23:59:59 GMT` and `Link: <https://docs.atlas.col/migrar/2026-11-01>; rel=\"deprecation\"`, exactly like that; the new one carries none of the three. After the Sunset instant (`ctx.agora()` in ms), the old version answers 410 in problem+json, with `type`, the same `Link` and nothing from the new format. Anyone sending no header stays on the old one: after the Sunset, they get a 410 too."),
     _SUNSET12_INI,
     [{"nome": L("A versão antiga avisa em toda resposta", "The old version gives notice on every response"), "dados": _dp12(),
       "passos": [_get12("4512", espera={"status": 200, "cabecalhos": {"Deprecation": "@1796083200", "Sunset": _SUNSET12, "Link": _LINK12}}),
                  _get12("4513", {"Atlas-Versao": "2025-06-01"}, espera={"status": 200, "cabecalhos": {"Deprecation": "@1796083200", "Sunset": _SUNSET12}})]},
      {"nome": L("A versão nova não leva aviso", "The new version carries no notice"), "dados": _dp12(),
       "passos": [_get12("4512", {"Atlas-Versao": "2026-11-01"}, espera={"status": 200, "cabecalhos": {"Deprecation": False, "Sunset": False}})]},
      {"nome": L("Um dia antes ainda responde; passou o Sunset, 410 com o caminho da migração", "A day before it still answers; past the Sunset, a 410 with the way to migrate"), "dados": _dp12(),
       "passos": [_get12("4512", {"Atlas-Versao": "2025-06-01"}, avancar=_ATE_SUNSET12 - 86401, espera={"status": 200, "campos": {"valor": 12.5}}),
                  _get12("4512", {"Atlas-Versao": "2025-06-01"}, avancar=86401, espera={"status": 410, "cabecalhos": {"Content-Type": "application/problem+json", "Link": _LINK12}, "campos": {"status": 410}, "tem": ["type"]}),
                  _get12("4512", {"Atlas-Versao": "2026-11-01"}, espera={"status": 200, "campos": {"valor_centavos": 1250}})]},
      {"nome": L("Sem cabeçalho depois do Sunset: 410, nunca a versão nova em silêncio", "No header after the Sunset: a 410, never the new version silently"), "dados": _dp12(),
       "passos": [_get12("4512", avancar=_ATE_SUNSET12, espera={"status": 410, "naoTem": ["valor_centavos", "valor"]})]}],
     _SUNSET12_SOL,
     L("Os três cabeçalhos são constantes e entram só no ramo da versão antiga; quem automatizou a leitura (como a Cupim) recebe o aviso em toda chamada, seis meses antes. `Date.parse(SUNSET)` dá o instante do desligamento em ms, comparável com `ctx.agora()`. A armadilha está no último teste: quando a antiga sai, é tentador mudar o padrão para a nova, e todo cliente sem cabeçalho passaria a ler centavos como reais sem nenhum erro. Com o 410 explicado, a falha é barulhenta, chega com o caminho da migração no `Link`, e a versão nova continua respondendo normalmente para quem já migrou.",
       "The three headers are constants and only go on the old version's branch; anyone who automated reading them (like Cupim) gets the notice on every call, six months ahead. `Date.parse(SUNSET)` gives the switch-off instant in ms, comparable with `ctx.agora()`. The trap is in the last test: when the old version goes, it's tempting to change the default to the new one, and every client without the header would start reading cents as reais with no error at all. With an explained 410, the failure is loud, arrives with the way to migrate in the `Link`, and the new version keeps answering normally for those who have already migrated."),
     [L("Em que ponto do código você já sabe a versão e a hora, antes de montar o corpo?", "At what point in the code do you already know the version and the time, before building the body?"),
      L("`if (versao === ANTIGA && ctx.agora() > Date.parse(SUNSET)) return problema(410, ..., { link: LINK_MIGRACAO });` e, no 200 da antiga, `Object.assign(cabecalhos, { deprecation, sunset, link })`.", "`if (versao === ANTIGA && ctx.agora() > Date.parse(SUNSET)) return problema(410, ..., { link: LINK_MIGRACAO });` and, on the old version's 200, `Object.assign(cabecalhos, { deprecation, sunset, link })`.")])],
  oficina(L("Caso novo, do jeito que Stripe faz: cada conta tem uma versão fixada em `ctx.dados.contas[chave].versao`, e a chave vem em `Authorization: Bearer <chave>`. Chave ausente ou desconhecida: 401 com `WWW-Authenticate`. Sem `Atlas-Versao`, vale a versão fixada da conta; com o cabeçalho, ele vence. Toda chamada que cair na versão antiga é contada com `contarAntiga(ctx, chave)`, inclusive as barradas, porque o painel usa isso para saber quem falta migrar. Durante um brownout anunciado (`ctx.dados.brownouts`, pares `[inicioMs, fimMs)`), a versão antiga responde 410 em problem+json; a nova segue normal.",
     "New case, the way Stripe does it: each account has a pinned version in `ctx.dados.contas[chave].versao`, and the key comes in `Authorization: Bearer <chave>`. Missing or unknown key: 401 with `WWW-Authenticate`. Without `Atlas-Versao`, the account's pinned version applies; with the header, the header wins. Every call that lands on the old version is counted with `contarAntiga(ctx, chave)`, including the blocked ones, because the dashboard uses this to see who still has to migrate. During an announced brownout (`ctx.dados.brownouts`, `[inicioMs, fimMs)` pairs), the old version answers 410 in problem+json; the new one carries on as normal."),
   _CONTAS12_INI,
   [{"nome": L("Conta fixada na antiga, sem cabeçalho: antiga, e contada", "Account pinned to the old version, no header: old version, and counted"), "dados": _dc12() | {"brownouts": []},
     "passos": [_get12("4512", {"Authorization": "Bearer cupim-prod"}, espera={"status": 200, "campos": {"valor": 12.5}, "dados": {"uso.cupim-prod": 1}})]},
    {"nome": L("O cabeçalho vence a fixação e não conta como antiga", "The header beats the pin and doesn't count as old"), "dados": _dc12() | {"brownouts": []},
     "passos": [_get12("4512", {"Authorization": "Bearer cupim-prod", "Atlas-Versao": "2026-11-01"}, espera={"status": 200, "campos": {"valor_centavos": 1250}, "naoTem": ["valor"], "dados": {"uso": {}}})]},
    {"nome": L("Brownout: 410 só para a antiga, e a tentativa conta", "Brownout: a 410 only for the old version, and the attempt counts"), "dados": _dc12(),
     "passos": [_get12("4512", {"Authorization": "Bearer boreal-prod"}, espera={"status": 410, "cabecalhos": {"Content-Type": "application/problem+json"}, "dados": {"uso.boreal-prod": 1}}),
                _get12("4512", {"Authorization": "Bearer brejo-prod"}, espera={"status": 200, "campos": {"valor_centavos": 1250}}),
                _get12("4512", {"Authorization": "Bearer boreal-prod"}, avancar=3601, espera={"status": 200, "campos": {"valor": 12.5}, "dados": {"uso.boreal-prod": 2}})]},
    {"nome": L("Chave desconhecida: 401, e nada contado", "Unknown key: 401, and nothing counted"), "dados": _dc12(),
     "passos": [_get12("4512", {"Authorization": "Bearer sk_test_boreal"}, espera={"status": 401, "cabecalhos": {"WWW-Authenticate": True}, "dados": {"uso": {}}}),
                _get12("4512", {}, espera={"status": 401})]}],
   _CONTAS12_SOL,
   L("A versão efetiva sai de duas fontes, nessa ordem: o cabeçalho, se veio, e a fixação da conta. É o que permite à Cupim testar a nova numa chamada só, sem mudar a conta inteira. Contar por chave transforma “71% do tráfego” num nome e num número para a Dona Ruth ligar. A tentativa barrada no brownout também conta: é justamente ela que revela quem ainda depende da antiga sem ter dito nada. E o brownout só afeta quem está na antiga: a Brejo, já migrada, nem percebe.",
     "The effective version comes from two sources, in this order: the header, if present, and the account's pin. That's what lets Cupim try the new version on a single call, without changing the whole account. Counting per key turns “71% of the traffic” into a name and a number for Ruth to call. The attempt blocked during the brownout counts too: that's exactly what reveals who still depends on the old version without having said anything. And the brownout only affects those on the old version: Brejo, already migrated, doesn't even notice."),
   [L("Separe em passos: quem é a conta, qual a versão efetiva, e só então o que acontece com a versão antiga.", "Split it into steps: who the account is, what the effective version is, and only then what happens with the old version."),
    L("`const versao = pedido.cabecalhos[\"atlas-versao\"] ?? conta.versao;` e, se for a antiga: `contarAntiga(ctx, chave)` e `ctx.dados.brownouts.some(([i, f]) => agora >= i && agora < f)` para o 410.", "`const versao = pedido.cabecalhos[\"atlas-versao\"] ?? conta.versao;` and, if it's the old one: `contarAntiga(ctx, chave)` and `ctx.dados.brownouts.some(([i, f]) => agora >= i && agora < f)` for the 410.")]),
  L("Guarde **um** formato, traduza **por versão** na saída, avise **na resposta** e desligue com **410**, nunca trocando o padrão em silêncio.", "Store **one** format, translate **per version** on the way out, give notice **in the response** and switch off with a **410**, never changing the default silently."),
  [escolha(L("A versão antiga sai do ar. O que acontece com quem não manda `Atlas-Versao`?", "The old version goes offline. What happens to clients that don't send `Atlas-Versao`?"),
     [(L("Passa a receber a versão nova automaticamente", "They start getting the new version automatically"), False, L("Quebra silenciosa: centavos lidos como reais, campos sumidos sem erro.", "A silent break: cents read as reais, fields gone with no error.")),
      (L("Recebe 410 com o caminho da migração", "They get a 410 with the way to migrate"), True, L("Isso: a padrão era a antiga, e ela foi desligada de forma explícita.", "Right: the default was the old version, and it was switched off explicitly.")),
      (L("Continua na antiga para sempre", "They stay on the old version forever"), False, L("Aí a versão nunca é desligada, e o Sunset não vale nada.", "Then the version is never switched off, and the Sunset means nothing."))],
     L("Mudar a versão padrão é uma mudança incompatível para todos que não mandam o cabeçalho. O desligamento explícito é o 410.", "Changing the default version is a breaking change for everyone who doesn't send the header. The explicit switch-off is the 410."), [L("Qual era a versão de quem não manda cabeçalho?", "What version were header-less clients on?"), L("Barulhento é melhor que silencioso.", "Loud beats silent.")])],
  resumo=L("O deploy mandou o formato novo para todo mundo; agora é preciso servir duas versões, avisar a antiga na resposta e desligá-la na data sem quebrar ninguém em silêncio.", "The deploy sent the new format to everyone; now two versions have to be served, the old one announced in the response and switched off on the date without silently breaking anyone."),
  oficina=True))
