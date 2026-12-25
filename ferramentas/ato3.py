"""Ato 3 · Diagnosticar: mundos 7 (Performance), 8 (Async) e 9 (Events)."""
from conteudo import *

M = []

# ======================= Mundo 7 · Performance =======================
M.append(missao("m07a", 7, L("A conta de outra formiga", "Someone else's account"), "ada",
  L("Segunda, 09:00: para aliviar o portão, um deploy pôs `Cache-Control: public, max-age=300` em **todas** as respostas GET. A carga caiu 70%. Às 09:12 chegou o primeiro aviso: o Caio abriu `GET /conta` e viu o endereço e o saldo da Bia. Em 14 minutos foram 37 avisos iguais. A CDN Cobertura, que fica na frente do portão, está guardando o que não devia.",
    "Monday, 09:00: to take load off the gate, a deploy added `Cache-Control: public, max-age=300` to **every** GET response. Load dropped by 70%. At 09:12 the first report came in: Caio opened `GET /conta` and saw Bia's address and balance. Within 14 minutes there were 37 identical reports. The Cobertura CDN, which sits in front of the gate, is storing what it shouldn't."),
  L("O cache HTTP segue a **RFC 9111**. `max-age=N` diz por quantos segundos a cópia vale sem perguntar à origem. `public` deixa caches **compartilhados** (CDN, proxy) guardarem; `private` só deixa o cache do próprio navegador; `no-store` proíbe guardar em qualquer lugar, e é o certo para dado sensível. `no-cache` **não** quer dizer \"não guarde\": a cópia pode ser guardada, mas precisa ser revalidada antes de cada uso. Na revalidação, o cliente manda `If-None-Match` com o `ETag` que tem; se nada mudou, a origem responde **304 Not Modified** sem corpo. E `Vary` diz quais cabeçalhos do pedido entram na chave do cache, como `Vary: Accept-Language`.",
    "HTTP caching follows **RFC 9111**. `max-age=N` says for how many seconds the copy is fresh without asking the origin. `public` lets **shared** caches (CDN, proxy) store it; `private` allows only the browser's own cache; `no-store` forbids storing it anywhere, and is right for sensitive data. `no-cache` does **not** mean \"don't store\": the copy may be stored, but must be revalidated before every use. To revalidate, the client sends `If-None-Match` with the `ETag` it holds; if nothing changed, the origin replies **304 Not Modified** with no body. And `Vary` says which request headers form part of the cache key, as in `Vary: Accept-Language`."),
  [termo(L("Cache compartilhado", "Shared cache"), L("Cache usado por muitos clientes ao mesmo tempo, como uma CDN. Só pode guardar o que serve igual para todos.", "A cache used by many clients at once, such as a CDN. It may only store what is the same for everyone.")),
   termo(L("Revalidação", "Revalidation"), L("Perguntar à origem se a cópia ainda vale, com `If-None-Match` e `ETag`; a resposta 304 dispensa o corpo.", "Asking the origin whether the copy is still valid, with `If-None-Match` and `ETag`; a 304 reply skips the body.")),
   termo(L("Vary", "Vary"), L("Cabeçalho da resposta que lista quais cabeçalhos do pedido separam uma cópia da outra.", "Response header listing which request headers tell one stored copy from another."))],
  [escolha(L("Este é o pedido do Caio e a resposta que ele recebeu. O que explica o vazamento?", "This is Caio's request and the response he got. What explains the leak?"),
     [(L("Com `public`, a CDN guardou a resposta da Bia e a serve a todos na mesma URL", "With `public`, the CDN stored Bia's response and serves it to all on that URL"), True,
       L("Isso: `Age: 212` e `X-Cache: HIT` mostram que a resposta veio do cache, não da origem. A chave do cache é a URL, que é igual para todos.", "Right: `Age: 212` and `X-Cache: HIT` show the response came from the cache, not the origin. The cache key is the URL, which is the same for everyone.")),
      (L("O navegador do Caio reaproveitou um cookie de sessão antigo da Bia, salvo no disco", "Caio's browser reused an old session cookie of Bia's saved on that machine"), False,
       L("O pedido leva o token do próprio Caio. Se a origem tivesse respondido, ela usaria esse token; quem respondeu foi a CDN.", "The request carries Caio's own token. Had the origin replied, it would have used that token; the CDN answered instead.")),
      (L("A CDN separa as cópias por `Authorization`, mas o token do Caio expirou", "The CDN keys copies by `Authorization`, but Caio's token had expired"), False,
       L("Nenhum cache separa por `Authorization` sozinho. Com `public`, a RFC 9111 deixa a CDN guardar mesmo um pedido autenticado.", "No cache keys by `Authorization` on its own. With `public`, RFC 9111 lets the CDN store even an authenticated request."))],
     L("`public` autoriza a CDN a guardar respostas de pedidos com `Authorization`. A chave é a URL, e `/conta` é a mesma URL para todos: a primeira resposta guardada, a da Bia, passou a ser servida a todo mundo por 5 minutos.", "`public` allows the CDN to store responses to requests with `Authorization`. The key is the URL, and `/conta` is the same URL for everyone: the first stored response, Bia's, was served to everyone for 5 minutes."),
     [L("Quem respondeu: a origem ou a CDN? Olhe `Age` e `X-Cache`.", "Who answered: the origin or the CDN? Look at `Age` and `X-Cache`."), L("A CDN monta a chave com a URL. `/conta` é diferente para cada usuário?", "The CDN builds the key from the URL. Is `/conta` a different URL for each user?")],
     contexto=troca(L("Pedido do Caio, 09:12:41", "Caio's request, 09:12:41"), "GET /conta HTTP/1.1\nHost: api.atlas.colonia\nAuthorization: Bearer eyJ...caio\n\nHTTP/1.1 200 OK\nCache-Control: public, max-age=300\nAge: 212\nX-Cache: HIT\nContent-Type: application/json\n\n{\"nome\":\"Bia\",\"endereco\":\"Galeria 4, câmara 12\",\"saldo\":318}")),
   numero(L("Na resposta acima, `max-age=300` e `Age: 212`. Por quantos segundos mais a CDN ainda pode servir essa cópia sem perguntar à origem?", "In the response above, `max-age=300` and `Age: 212`. For how many more seconds can the CDN serve this copy without asking the origin?"),
     88, L("`Age` é quanto tempo a cópia já passou no cache. Ela fica fresca enquanto Age < max-age: 300 − 212 = **88 s**. Corrigir o cabeçalho na origem não apaga cópias já guardadas: no incidente, era preciso também **purgar** a CDN.", "`Age` is how long the copy has already spent in the cache. It stays fresh while Age < max-age: 300 − 212 = **88 s**. Fixing the header at the origin doesn't delete copies already stored: in the incident, the CDN also had to be **purged**."),
     [L("`Age` é a idade atual da cópia, em segundos.", "`Age` is the copy's current age, in seconds."), L("Validade total menos a idade.", "Total lifetime minus the age.")], unidade="s", tolerancia=0.01,
     dica_erro=L("Não some: subtraia a idade da validade.", "Don't add: subtract the age from the lifetime."),
     contexto=troca(L("Cabeçalhos", "Headers"), "Cache-Control: public, max-age=300\nAge: 212")),
   classificar(L("A Ada pede uma política por rota. Escolha a diretiva de cada resposta.", "Ada asks for a policy per route. Choose the directive for each response."),
     [("nostore", L("no-store", "no-store")), ("private", L("private, max-age=60", "private, max-age=60")), ("public", L("public, max-age=60", "public, max-age=60"))],
     [(L("GET /conta/extrato (saldo, endereço, últimos pedidos)", "GET /conta/extrato (balance, address, latest orders)"), "nostore"),
      (L("GET /catalogo/sementes (igual para todas as colônias)", "GET /catalogo/sementes (same for every colony)"), "public"),
      (L("GET /me/preferencias (tema e idioma do usuário)", "GET /me/preferencias (the user's theme and language)"), "private"),
      (L("GET /colonias/7/mapa (mapa público das galerias)", "GET /colonias/7/mapa (public map of the tunnels)"), "public"),
      (L("POST /sessoes → resposta com o token de acesso", "POST /sessoes → response with the access token"), "nostore")],
     L("O que é igual para todos pode ir para a CDN (`public`). O que é de um usuário, mas inofensivo, pode ficar no navegador dele (`private`). Dado sensível e tokens não ficam em cache nenhum (`no-store`): num computador compartilhado, o botão Voltar mostraria o extrato a quem sentasse depois.", "What is the same for everyone can go to the CDN (`public`). What belongs to one user but is harmless can stay in their browser (`private`). Sensitive data and tokens stay in no cache at all (`no-store`): on a shared computer, the Back button would show the statement to whoever sat down next."),
     [L("Pergunte duas coisas: é igual para todos? E se outra pessoa vir, é grave?", "Ask two things: is it the same for everyone? And if someone else saw it, would it matter?"), L("O mapa público vai para a CDN; o token não fica guardado em lugar nenhum.", "The public map goes to the CDN; the token is stored nowhere.")]),
   escolha(L("O Tico quer proteger o extrato e propõe `Cache-Control: no-cache`, \"porque assim nada fica guardado\". O que você responde?", "Tico wants to protect the statement and suggests `Cache-Control: no-cache`, \"because then nothing gets stored\". What do you say?"),
     [(L("Está certo: `no-cache` e `no-store` são sinônimos na RFC 9111", "That's right: `no-cache` and `no-store` are synonyms in RFC 9111"), False,
       L("Não são. A RFC 9111 define os dois com efeitos diferentes.", "They aren't. RFC 9111 defines them with different effects.")),
      (L("`no-cache` deixa guardar e só exige revalidar; o certo é `no-store`", "`no-cache` allows storing and only requires revalidation; use `no-store`"), True,
       L("Isso: com `no-cache` a cópia existe em disco, só não é usada sem perguntar à origem.", "Right: with `no-cache` the copy exists on disk, it just isn't used without asking the origin.")),
      (L("Melhor `max-age=0`, que apaga a cópia assim que ela chega", "Better `max-age=0`, which deletes the copy as soon as it arrives"), False,
       L("`max-age=0` só torna a cópia velha na hora; ela ainda pode ser guardada e até servida em alguns casos.", "`max-age=0` only makes the copy stale immediately; it can still be stored and even served in some cases."))],
     L("`no-cache` = guarde, mas pergunte antes de usar. `no-store` = não guarde. Para dado sensível, a diretiva é **`no-store`**.", "`no-cache` = store it, but ask before using it. `no-store` = don't store it. For sensitive data, the directive is **`no-store`**."),
     [L("Leia o nome com cuidado: \"no-cache\" proíbe o quê, exatamente?", "Read the name carefully: what exactly does \"no-cache\" forbid?"), L("Uma das duas proíbe usar sem revalidar; a outra proíbe guardar.", "One forbids use without revalidation; the other forbids storing.")]),
   numero(L("O catálogo tem 380 KB e é revalidado 12.000 vezes por minuto. Em 95% das vezes nada mudou. Com `ETag` e `If-None-Match`, e ignorando o tamanho dos 304, quantos MB por minuto ainda saem com corpo inteiro? (1 MB = 1.000 KB)", "The catalogue is 380 KB and is revalidated 12,000 times a minute. 95% of the time nothing has changed. With `ETag` and `If-None-Match`, and ignoring the size of the 304s, how many MB a minute still go out with a full body? (1 MB = 1,000 KB)"),
     228, L("Só 5% mudaram: 12.000 × 0,05 = 600 respostas 200 com corpo. 600 × 380 KB = 228.000 KB = **228 MB** por minuto, contra 4.560 MB sem ETag. Os outros 11.400 recebem 304, só com cabeçalhos.", "Only 5% changed: 12,000 × 0.05 = 600 200 responses with a body. 600 × 380 KB = 228,000 KB = **228 MB** a minute, against 4,560 MB without ETag. The other 11,400 get a 304, headers only."),
     [L("Quantas das 12.000 revalidações encontram o catálogo mudado?", "How many of the 12,000 revalidations find the catalogue changed?"), L("600 respostas com corpo, cada uma com 380 KB.", "600 responses with a body, each 380 KB.")], unidade="MB", tolerancia=0.02,
     dica_erro=L("Só os 5% que mudaram levam o corpo; os 304 contam como zero.", "Only the 5% that changed carry the body; the 304s count as zero.")),
   escolha(L("Depois de corrigir o vazamento, a Estação Norte, que usa inglês, começa a receber o catálogo em português. Qual é a correção?", "After fixing the leak, Estação Norte, which uses English, starts getting the catalogue in Portuguese. What's the fix?"),
     [(L("Trocar para `private`, para cada navegador ter a sua cópia", "Switch to `private`, so each browser has its own copy"), False,
       L("Resolve o idioma, mas tira o catálogo inteiro da CDN e devolve a carga à origem.", "It fixes the language, but takes the whole catalogue off the CDN and puts the load back on the origin.")),
      (L("Pôr o idioma no `ETag`, como `\"v41-en\"`, para separar as cópias", "Put the language in the `ETag`, as in `\"v41-en\"`, to separate the copies"), False,
       L("O `ETag` identifica a versão para revalidar; ele não entra na chave do cache.", "The `ETag` identifies the version for revalidation; it isn't part of the cache key.")),
      (L("Responder com `Vary: Accept-Language`", "Respond with `Vary: Accept-Language`"), True,
       L("Isso: a CDN passa a guardar uma cópia por valor de `Accept-Language`.", "Right: the CDN now stores one copy per `Accept-Language` value."))],
     L("A origem escolhe o idioma pelo `Accept-Language`, mas não avisou o cache. **`Vary: Accept-Language`** faz esse cabeçalho entrar na chave. Na prática, normalize o valor (só `pt` ou `en`) para não criar uma cópia para cada variação como `en-GB,en;q=0.9`.", "The origin picks the language from `Accept-Language` but didn't tell the cache. **`Vary: Accept-Language`** puts that header into the key. In practice, normalise the value (just `pt` or `en`) so you don't create one copy for every variant such as `en-GB,en;q=0.9`."),
     [L("A resposta depende de qual cabeçalho do pedido?", "The response depends on which request header?"), L("Existe um cabeçalho que diz ao cache para separar as cópias por esse valor.", "There's a header telling the cache to separate copies by that value.")],
     contexto=troca(L("Pedido da Estação Norte", "Estação Norte's request"), "GET /catalogo/sementes\nAccept-Language: en-GB\n\nHTTP/1.1 200 OK\nCache-Control: public, max-age=60\nContent-Language: pt-BR\nAge: 41\nX-Cache: HIT")),
   escolha(L("Para cortar banda, a Ada liga gzip na origem: o catálogo de 380 KB cai para cerca de 60 KB quando o cliente manda `Accept-Encoding: gzip`. No dia seguinte, o leitor de etiquetas da Galeria 2, que não manda `Accept-Encoding`, recebe da CDN bytes ilegíveis. O que faltou?", "To cut bandwidth, Ada turns on gzip at the origin: the 380 KB catalogue drops to about 60 KB when the client sends `Accept-Encoding: gzip`. Next day, Galeria 2's label reader, which sends no `Accept-Encoding`, gets unreadable bytes from the CDN. What was missing?"),
     [(L("Trocar o `Content-Type` para `application/gzip` nas respostas comprimidas, para o cliente saber", "Switch `Content-Type` to `application/gzip` on compressed responses, so the client knows"), False,
       L("O tipo continua JSON; a compressão é uma codificação do conteúdo, dita em `Content-Encoding: gzip`. Mudar o tipo quebra todo cliente, e a CDN continua misturando as cópias.", "The type is still JSON; compression is a content coding, stated in `Content-Encoding: gzip`. Changing the type breaks every client, and the CDN still mixes up the copies.")),
      (L("Responder com `Vary: Accept-Encoding`", "Respond with `Vary: Accept-Encoding`"), True,
       L("Isso: a CDN passa a guardar a cópia comprimida e a crua separadas e entrega cada uma a quem pediu.", "Right: the CDN now stores the compressed and the plain copies separately and gives each to whoever asked for it.")),
      (L("Mandar `Transfer-Encoding: gzip`, que qualquer cliente HTTP descomprime sozinho no caminho", "Send `Transfer-Encoding: gzip`, which any HTTP client decompresses on its own along the way"), False,
       L("`Transfer-Encoding` vale só salto a salto no HTTP/1.1, não existe no HTTP/2 e quase nenhum cliente aceita gzip nele. A cópia guardada na CDN continua sem separação.", "`Transfer-Encoding` is hop-by-hop in HTTP/1.1 only, doesn't exist in HTTP/2 and hardly any client accepts gzip in it. The copy stored at the CDN is still not separated."))],
     L("Compressão é negociada: o cliente diz o que aceita em `Accept-Encoding`, e a origem responde com `Content-Encoding`. Como a resposta muda conforme esse cabeçalho, ela precisa de **`Vary: Accept-Encoding`**, senão a CDN serve a primeira cópia que guardou para todos. Em JSON repetitivo, gzip ou brotli costumam cortar 80% ou mais: 12.000 × 320 KB poupados são quase 4 GB por minuto. O outro lado do tamanho é não mandar o que ninguém usa: paginação e campos enxutos.", "Compression is negotiated: the client says what it accepts in `Accept-Encoding`, and the origin replies with `Content-Encoding`. Since the response changes with that header, it needs **`Vary: Accept-Encoding`**, or the CDN serves the first copy it stored to everyone. On repetitive JSON, gzip or brotli usually cut 80% or more: 12,000 × 320 KB saved is almost 4 GB a minute. The other side of size is not sending what nobody uses: pagination and lean fields."),
     [L("A cópia que a CDN guardou depende de qual cabeçalho do pedido?", "Which request header does the CDN's stored copy depend on?"), L("É o mesmo remédio do idioma, para outro cabeçalho.", "It's the same remedy as for the language, for another header.")]),
   bancada(L("Configure o cache das duas rotas para passar na bateria de testes da Dona Ruth: sem vazamento, sem sobrecarga e sem preço velho.", "Configure caching for both routes to pass Dona Ruth's test battery: no leaks, no overload and no stale prices."),
     [("conta", L("Cache-Control de GET /conta", "Cache-Control on GET /conta"), [("public", L("public, max-age=300", "public, max-age=300")), ("private", L("private, max-age=300", "private, max-age=300")), ("nostore", L("no-store", "no-store"))]),
      ("catalogo", L("Cache-Control de GET /catalogo", "Cache-Control on GET /catalogo"), [("nostore", L("no-store", "no-store")), ("curto", L("public, max-age=60", "public, max-age=60")), ("longo", L("public, max-age=86400", "public, max-age=86400"))]),
      ("vary", L("Vary no catálogo", "Vary on the catalogue"), [("nada", L("sem Vary", "no Vary")), ("idioma", L("Vary: Accept-Language", "Vary: Accept-Language"))]),
      ("etag", L("Validação no catálogo", "Validation on the catalogue"), [("sem", L("sem ETag", "no ETag")), ("etag", L("ETag + If-None-Match → 304", "ETag + If-None-Match → 304"))])],
     {"conta": "public", "catalogo": "nostore", "vary": "nada", "etag": "sem"},
     [teste(L("Dois usuários pela CDN", "Two users through the CDN"), "GET /conta  (Bia, 10:00:00)\nGET /conta  (Caio, 10:00:20)",
        [caso({"conta": "public"}, "Caio ← 200 · X-Cache: HIT · {\"nome\":\"Bia\",\"saldo\":318}  ← dado de outra pessoa", False),
         caso({}, "Caio ← 200 · X-Cache: MISS · {\"nome\":\"Caio\",\"saldo\":75}", True)]),
      teste(L("Terminal compartilhado da biblioteca", "Shared library terminal"), "Bia: GET /conta, sai da sessão\nPróxima pessoa: botão Voltar",
        [caso({"conta": "nostore"}, L("O navegador pede de novo à origem → 401 Unauthorized (sessão encerrada)", "The browser asks the origin again → 401 Unauthorized (session ended)"), True),
         caso({}, L("Página servida do disco do navegador: endereço e saldo da Bia na tela", "Page served from the browser's disk: Bia's address and balance on screen"), False)]),
      teste(L("Pico de 12.000 pedidos/min no catálogo", "Peak of 12,000 requests/min on the catalogue"), "GET /catalogo/sementes  × 12.000/min",
        [caso({"catalogo": "nostore"}, L("Origem recebe 12.000/min · CPU 97% · p99 4,8 s", "Origin gets 12,000/min · CPU 97% · p99 4.8 s"), False),
         caso({}, L("Origem recebe ~1 pedido/min por idioma · p99 40 ms", "Origin gets ~1 request/min per language · p99 40 ms"), True)]),
      teste(L("Preço mudou às 10:00", "Price changed at 10:00"), "PUT /catalogo/sementes/girassol {\"preco\":15}  (10:00)\nGET /catalogo/sementes  (10:05)",
        [caso({"catalogo": "longo"}, L("200 · Age: 61200 · girassol: 12  ← preço de ontem, servido até as 17h05 de hoje", "200 · Age: 61200 · girassol: 12  ← yesterday's price, served until 17:05 today"), False),
         caso({}, "200 · girassol: 15", True)]),
      teste(L("Cliente em inglês", "English-language client"), "GET /catalogo/sementes\nAccept-Language: en",
        [caso({"catalogo": "nostore"}, "200 · Content-Language: en (direto da origem)", True),
         caso({"vary": "idioma"}, "200 · Content-Language: en · X-Cache: HIT", True),
         caso({}, "200 · Content-Language: pt-BR · X-Cache: HIT  ← cópia de outro idioma", False)]),
      teste(L("Revalidação depois de expirar", "Revalidation after expiry"), "GET /catalogo/sementes\nIf-None-Match: \"v41\"",
        [caso({"etag": "etag"}, "304 Not Modified · 0 bytes de corpo", True),
         caso({}, "200 OK · 380 KB  ← o catálogo inteiro de novo, sem mudança", False)])],
     {"conta": "nostore", "catalogo": "curto", "vary": "idioma", "etag": "etag"},
     L("Dado pessoal e sensível: **no-store** (nem CDN, nem disco do navegador). Catálogo: **public** com validade curta, **Vary: Accept-Language** e **ETag** para revalidar barato. Um dia inteiro de cache tira toda a carga, mas serve preço velho por horas; desligar o cache acerta o preço e derruba a origem. Na prática, use `public, max-age=60, s-maxage=300, stale-while-revalidate=30` e purgue a URL na CDN quando o preço mudar. `s-maxage` dá à CDN uma vida diferente da do navegador, e `stale-while-revalidate` e `stale-if-error` (RFC 5861) deixam servir a cópia velha por alguns segundos enquanto revalida ou se a origem falhar. Confira se a sua CDN respeita `Vary` ou se a chave de cache precisa ser configurada nela.", "Personal, sensitive data: **no-store** (neither CDN nor browser disk). Catalogue: **public** with a short lifetime, **Vary: Accept-Language** and an **ETag** for cheap revalidation. A whole day of caching removes all the load but serves stale prices for hours; switching caching off gets the price right and brings the origin down. In practice, use `public, max-age=60, s-maxage=300, stale-while-revalidate=30` and purge the URL at the CDN when the price changes. `s-maxage` gives the CDN a different lifetime from the browser's, and `stale-while-revalidate` and `stale-if-error` (RFC 5861) allow the stale copy to be served for a few seconds while revalidating or if the origin fails. Check whether your CDN honours `Vary` or whether the cache key has to be configured there."),
     [L("Para cada teste que falha, pergunte: o problema é guardar demais, guardar de menos ou guardar sem separar?", "For each failing test, ask: is the problem storing too much, too little, or without separating?"), L("A conta não fica em cache nenhum; o catálogo fica na CDN por pouco tempo, separado por idioma e com ETag.", "The account stays in no cache; the catalogue stays on the CDN briefly, split by language and with an ETag.")],
     contexto=nota(L("Uma CDN fica entre os clientes e o portão. Ela obedece ao `Cache-Control` e ao `Vary` que a origem manda.", "A CDN sits between the clients and the gate. It obeys the `Cache-Control` and `Vary` the origin sends.")))],
  escolha(L("Um parceiro sugere, para `GET /pedidos/{id}/recibo` (pedido autenticado), usar `Cache-Control: public, max-age=600` com `Vary: Authorization`, \"para cada token ter a sua cópia na CDN\". Qual é a melhor avaliação?", "For `GET /pedidos/{id}/recibo` (an authenticated request), a partner suggests `Cache-Control: public, max-age=600` with `Vary: Authorization`, \"so each token gets its own copy on the CDN\". What's the best assessment?"),
     [(L("Ótima ideia: separa por usuário e ainda tira toda a carga da origem", "Great idea: it separates by user and still takes the load off the origin"), False,
       L("Cada token novo é uma cópia nova, então quase nunca há acerto; e um erro de configuração do Vary vira vazamento.", "Every new token is a new copy, so there are almost no hits; and one Vary misconfiguration becomes a leak.")),
      (L("Prefira `private` ou `no-store`: ganho pequeno, risco de vazar o recibo", "Prefer `private` or `no-store`: small gain, risk of leaking the receipt"), True,
       L("Isso: tokens mudam a cada login, então a taxa de acerto é baixa, e a segurança passa a depender de toda CDN tratar o Vary direito.", "Right: tokens change with every login, so the hit rate is low, and security now depends on every CDN handling Vary correctly.")),
      (L("Funciona igual sem o Vary, porque a CDN já separa pedidos autenticados", "It works the same without Vary, because the CDN already separates authenticated requests"), False,
       L("Foi exatamente esse engano que causou o incidente da conta da Bia.", "That exact mistake caused the incident with Bia's account."))],
     L("`Vary: Authorization` com `public` é tecnicamente possível, mas troca um ganho pequeno por um risco grande. Para resposta de um usuário só, `private` (ou `no-store`, se for sensível) é o caminho seguro.", "`Vary: Authorization` with `public` is technically possible, but it trades a small gain for a big risk. For a single user's response, `private` (or `no-store` if sensitive) is the safe route."),
     [L("Quantas vezes o mesmo token pede o mesmo recibo em 10 minutos?", "How often does the same token ask for the same receipt within 10 minutes?"), L("Ganho pequeno, risco de vazar: qual diretiva evita a CDN?", "Small gain, risk of a leak: which directive keeps it off the CDN?")]),
  L("Cache compartilhado só guarda o que é **igual para todos**; dado de um usuário é `private`, dado sensível é `no-store`.", "A shared cache stores only what is **the same for everyone**; one user's data is `private`, sensitive data is `no-store`."),
  [escolha(L("Uma resposta com `Cache-Control: no-cache` pode ser guardada pelo navegador?", "Can a response with `Cache-Control: no-cache` be stored by the browser?"),
     [(L("Não, nunca: é o mesmo que no-store", "No, never: it's the same as no-store"), False, L("Quem proíbe guardar é `no-store`.", "`no-store` is what forbids storing.")),
      (L("Sim, mas precisa revalidar antes de usar", "Yes, but it must revalidate before use"), True, L("Isso: guarda e pergunta à origem a cada uso.", "Right: it stores and asks the origin on every use.")),
      (L("Sim, e pode usar livremente por 60 s", "Yes, and it may use it freely for 60 s"), False, L("Nenhum prazo livre: cada uso pede revalidação.", "No free period: every use requires revalidation."))],
     L("`no-cache` guarda e revalida; `no-store` não guarda.", "`no-cache` stores and revalidates; `no-store` doesn't store."), [L("Qual das duas fala de guardar?", "Which of the two is about storing?"), L("A outra fala de revalidar.", "The other is about revalidating.")]),
   escolha(L("O que um 304 Not Modified economiza?", "What does a 304 Not Modified save?"),
     [(L("A ida até a origem", "The trip to the origin"), False, L("A ida acontece; o que não volta é o corpo.", "The trip still happens; what doesn't come back is the body.")),
      (L("O processamento de autenticação", "The authentication processing"), False, L("A origem ainda confere o pedido.", "The origin still checks the request.")),
      (L("O corpo da resposta", "The response body"), True, L("Isso: só cabeçalhos voltam.", "Right: only headers come back."))],
     L("Com 304, a origem confirma a versão e não reenvia o corpo.", "With a 304, the origin confirms the version and doesn't resend the body."), [L("A pergunta ainda chega à origem?", "Does the question still reach the origin?"), L("O que fica faltando na resposta?", "What's missing from the reply?")])],
  resumo=L("Um cache público na CDN passou a mostrar a conta de uma pessoa para outra.", "A public cache on the CDN started showing one person's account to another.")))

M.append(missao("m07b", 7, L("A chave que expirou e o balde que transbordou", "The key that expired and the bucket that overflowed"), "tico",
  L("Terça, 14:00:00: a chave `catalogo:v1` no cache (TTL 300 s, gravada às 13:55:00) expira. O portão recebe 2.000 pedidos por segundo nessa rota, e a consulta ao jardim de fungo leva 400 ms. O pool do banco tem 50 conexões. O p99 sobe de 30 ms para 9 s. Às 14:03, o script de uma colônia vizinha dispara 3.000 pedidos por segundo, e o limitador global de 1.000 por segundo começa a devolver 503 para **todos** os 41 clientes. O Tico acha que \"o banco ficou lento do nada\".",
    "Tuesday, 14:00:00: the cache key `catalogo:v1` (TTL 300 s, written at 13:55:00) expires. The gate gets 2,000 requests per second on that route, and the query to the fungus garden takes 400 ms. The database pool has 50 connections. p99 jumps from 30 ms to 9 s. At 14:03, a neighbouring colony's script fires 3,000 requests per second, and the global limiter of 1,000 per second starts returning 503 to **all** 41 clients. Tico thinks \"the database just got slow out of nowhere\"."),
  L("No **cache-aside**, a aplicação lê o cache; se não acha, lê o banco e grava no cache com um **TTL**. Na escrita, grava no banco e depois **apaga a chave**, para a próxima leitura recarregar. Cache em memória de cada réplica deixa réplicas com valores diferentes; um cache compartilhado (ou invalidação avisada a todas) resolve. Quando uma chave muito lida expira, milhares de leituras vão juntas ao banco: é o **estouro de cache** (stampede). Mitigações: só um pedido recarrega (lock), servir o valor velho enquanto um recarrega (stale-while-revalidate) e TTL com **jitter**. Para limitar uso, o **token bucket** tem capacidade B (a rajada) e reposição r fichas por segundo (o ritmo sustentado), aplicado **por chave de cliente**, e o excesso recebe **429 Too Many Requests** (RFC 6585) com `Retry-After` (RFC 9110). Para o cliente se regular **antes** do 429, informe a cota restante em cada resposta: os `X-RateLimit-*` do GitHub e de outras APIs, ou os campos `RateLimit` e `RateLimit-Policy` do rascunho do IETF (grupo httpapi).",
    "In **cache-aside**, the application reads the cache; on a miss, it reads the database and writes to the cache with a **TTL**. On a write, it writes to the database and then **deletes the key**, so the next read reloads it. Each replica's in-memory cache leaves replicas holding different values; a shared cache (or invalidation broadcast to all) fixes that. When a heavily read key expires, thousands of reads hit the database together: a **cache stampede**. Mitigations: only one request reloads (a lock), serve the stale value while one reloads (stale-while-revalidate), and TTL with **jitter**. To limit usage, a **token bucket** has capacity B (the burst) and refills r tokens per second (the sustained rate), applied **per client key**, and the excess gets **429 Too Many Requests** (RFC 6585) with `Retry-After` (RFC 9110). So the client can pace itself **before** the 429, report the remaining quota on every response: the `X-RateLimit-*` headers used by GitHub and other APIs, or the `RateLimit` and `RateLimit-Policy` fields from the IETF draft (httpapi working group)."),
  [termo(L("Cache-aside", "Cache-aside"), L("A aplicação consulta o cache, busca no banco quando falta e apaga a chave quando o dado muda.", "The application checks the cache, fetches from the database on a miss and deletes the key when the data changes.")),
   termo(L("Estouro de cache", "Cache stampede"), L("Muitos pedidos encontram a mesma chave vazia ao mesmo tempo e vão todos ao banco.", "Many requests find the same key empty at once and all go to the database.")),
   termo(L("Token bucket", "Token bucket"), L("Balde com B fichas que se repõe a r fichas por segundo; cada pedido gasta uma ficha.", "A bucket of B tokens refilled at r tokens per second; each request spends one token.")),
   termo(L("Lei de Little", "Little's law"), L("Itens em andamento = taxa de chegada × tempo de cada um. Com 25 pedidos/s de 0,4 s, há 10 em andamento, cada um segurando uma conexão.", "Items in progress = arrival rate × time each one takes. With 25 requests/s of 0.4 s, 10 are in progress, each holding a connection."))],
  [ordenar(L("Ponha em ordem o caminho de uma **escrita** no cache-aside, para a leitura seguinte não pegar preço velho.", "Put in order the path of a **write** in cache-aside, so the next read doesn't get a stale price."),
     [L("Recebe PUT /catalogo/sementes/girassol", "Receive PUT /catalogo/sementes/girassol"),
      L("Grava o preço novo no banco", "Write the new price to the database"),
      L("Confirma a transação", "Commit the transaction"),
      L("Apaga a chave catalogo:v1 no cache", "Delete the catalogo:v1 key from the cache"),
      L("A próxima leitura não acha a chave e recarrega do banco", "The next read misses the key and reloads from the database")],
     L("Apaga **depois** de confirmar. Se apagasse antes, uma leitura no meio do caminho recarregaria o valor antigo do banco e o cache ficaria velho até o TTL acabar. Apagar depois do commit fecha a janela maior, mas uma leitura lenta ainda pode regravar o valor antigo: ela lê o banco antes do commit, a escrita apaga a chave e a leitura grava o valor velho por cima. Por isso o TTL continua sendo a rede de segurança, e chaves com versão (`catalogo:v42`) eliminam o problema.", "Delete **after** committing. If you deleted first, a read in between would reload the old value from the database and the cache would stay stale until the TTL ran out. Deleting after commit closes the larger window, but a slow read can still write the old value back: it reads the database before the commit, the write deletes the key and the read then stores the old value on top. That's why the TTL remains the safety net, and versioned keys (`catalogo:v42`) remove the problem."),
     [L("O cache só pode ser limpo quando o banco já tem o valor novo.", "The cache may only be cleared once the database has the new value."), L("Grava, confirma, apaga, recarrega.", "Write, commit, delete, reload.")]),
   escolha(L("Depois de mudar o preço do girassol de 12 para 15, metade dos clientes ainda vê 12. O Tico diz que \"o banco está inconsistente\". Olhe o log. O que está acontecendo?", "After changing the sunflower price from 12 to 15, half the clients still see 12. Tico says \"the database is inconsistent\". Look at the log. What's going on?"),
     [(L("O banco tem réplicas de leitura atrasadas e metade das leituras cai numa réplica velha", "The database has lagging read replicas, and half the reads land on one that's seconds behind"), False,
       L("O log mostra `cache=hit` local nas respostas com 12: elas nem chegaram ao banco.", "The log shows a local `cache=hit` on the responses with 12: they never reached the database.")),
      (L("Cada réplica do portão tem cache em memória, e só a que recebeu o PUT apagou a chave", "Each gate replica has an in-memory cache, and only the one that got the PUT deleted the key"), True,
       L("Isso: a réplica B continua com o valor velho até o TTL acabar.", "Right: replica B keeps the old value until the TTL runs out.")),
      (L("O PUT foi gravado fora da transação e ainda não foi confirmado", "The PUT was written outside the transaction and hasn't been committed yet"), False,
       L("A réplica A já lê 15 do banco; o valor está confirmado.", "Replica A already reads 15 from the database; the value is committed."))],
     L("Cache **local** em cada réplica: a invalidação só acontece onde a escrita passou. Saídas: cache compartilhado (um Redis para todas), avisar todas as réplicas da invalidação, ou aceitar o atraso de um TTL curto, de forma consciente.", "A **local** cache in each replica: invalidation only happens where the write went. Options: a shared cache (one Redis for all), broadcasting the invalidation to every replica, or knowingly accepting the delay of a short TTL."),
     [L("As respostas com 12 vieram do banco ou do cache?", "Did the responses with 12 come from the database or the cache?"), L("Quem apagou a chave? Só uma das duas réplicas.", "Who deleted the key? Only one of the two replicas.")],
     contexto=troca(L("Log do portão", "Gate log"), "14:20:01 réplica=A PUT /catalogo/sementes/girassol preco=15 → 200 · cache.del catalogo:v1\n14:20:03 réplica=A GET /catalogo → girassol=15 cache=miss\n14:20:03 réplica=B GET /catalogo → girassol=12 cache=hit ttl_restante=241s\n14:20:04 réplica=B GET /catalogo → girassol=12 cache=hit ttl_restante=240s")),
   numero(L("Às 14:00:00 a chave expira. São 2.000 pedidos por segundo e cada recarga do banco leva 400 ms. Sem proteção, quantos pedidos vão ao banco buscar a mesma chave antes que a primeira recarga a grave de novo?", "At 14:00:00 the key expires. There are 2,000 requests per second, and each database reload takes 400 ms. Without protection, how many requests go to the database for the same key before the first reload writes it back?"),
     800, L("Durante os 0,4 s da primeira recarga, todo pedido encontra o cache vazio: 2.000 × 0,4 = **800** consultas iguais. Com só 50 conexões no pool, 750 esperam na fila, cada consulta fica mais lenta e a janela de 400 ms se estica: por isso o p99 foi a 9 s.", "During the 0.4 s of the first reload, every request finds the cache empty: 2,000 × 0.4 = **800** identical queries. With only 50 connections in the pool, 750 wait in line, each query slows down and the 400 ms window stretches: that's why p99 went to 9 s."),
     [L("Por quanto tempo a chave fica vazia?", "How long does the key stay empty?"), L("Pedidos por segundo vezes a duração da recarga.", "Requests per second times the reload time.")], tolerancia=0.01,
     dica_erro=L("400 ms são 0,4 s. Multiplique 2.000 por 0,4.", "400 ms is 0.4 s. Multiply 2,000 by 0.4.")),
   multipla(L("Quais medidas reduzem o estouro de cache nessa chave?", "Which measures reduce the stampede on this key?"),
     [(L("Só um pedido recarrega (lock ou single-flight); os outros esperam esse resultado", "Only one request reloads (lock or single-flight); the others wait for that result"), True),
      (L("Servir o valor velho por alguns segundos enquanto um pedido recarrega em segundo plano", "Serve the stale value for a few seconds while one request reloads in the background"), True),
      (L("Somar ao TTL um valor aleatório (jitter), para chaves gravadas juntas não expirarem juntas", "Add a random value (jitter) to the TTL, so keys written together don't expire together"), True),
      (L("Aumentar o pool do banco de 50 para 1.000 conexões", "Raise the database pool from 50 to 1,000 connections"), False),
      (L("Baixar o TTL de 300 s para 10 s, para a recarga ficar mais leve", "Cut the TTL from 300 s to 10 s, so the reload is lighter"), False)],
     L("Lock e stale-while-revalidate fazem só **uma** consulta por expiração; o jitter espalha as expirações de muitas chaves. Mais conexões só deixam 800 consultas iguais baterem no banco ao mesmo tempo. TTL menor faz o estouro acontecer 30 vezes mais.", "A lock and stale-while-revalidate do only **one** query per expiry; jitter spreads the expiries of many keys. More connections just let 800 identical queries hit the database at once. A shorter TTL makes the stampede happen 30 times as often."),
     [L("O problema é haver muitas consultas iguais, não poucas conexões.", "The problem is too many identical queries, not too few connections."), L("Três opções reduzem as consultas repetidas; duas pioram.", "Three options cut the repeated queries; two make things worse.")]),
   numero(L("O mesmo pool de 50 conexões atende `GET /pedidos?limite=50`, que busca a lista numa consulta e depois o cliente de cada pedido numa consulta separada, em série (N+1). Cada consulta leva 8 ms no p50, e a conexão fica presa até a última. A rota recebe 25 pedidos por segundo. Pela lei de Little, quantas conexões ela ocupa em média?", "The same 50-connection pool serves `GET /pedidos?limite=50`, which fetches the list in one query and then each order's customer in a separate query, one after another (N+1). Each query takes 8 ms at p50, and the connection is held until the last one. The route gets 25 requests per second. By Little's law, how many connections does it occupy on average?"),
     10.2, L("Cada pedido faz 1 + 50 = 51 consultas × 8 ms = 408 ms com a conexão presa. Conexões ocupadas = taxa × tempo = 25 × 0,408 = **10,2**. O p50 (mediana) é o tempo típico; o p99 é o tempo abaixo do qual ficam 99% das consultas. Quando o banco esquenta e o p99 de cada consulta chega a 40 ms, a mesma rota passa a segurar 25 × 51 × 0,04 = 51 conexões, mais que o pool inteiro. Buscar os 50 clientes numa consulta em lote (ou oferecer `?include=cliente` na API) derruba o tempo para 2 consultas e a ocupação para menos de 1.", "Each request makes 1 + 50 = 51 queries × 8 ms = 408 ms holding the connection. Busy connections = rate × time = 25 × 0.408 = **10.2**. The p50 (median) is the typical time; the p99 is the time under which 99% of queries fall. When the database heats up and each query's p99 reaches 40 ms, the same route ends up holding 25 × 51 × 0.04 = 51 connections, more than the whole pool. Fetching the 50 customers in one batched query (or offering `?include=cliente` in the API) brings it down to 2 queries and occupancy to under 1."),
     [L("Quanto tempo cada pedido segura a conexão?", "How long does each request hold the connection?"), L("51 consultas × 8 ms = 0,408 s; depois multiplique pela taxa.", "51 queries × 8 ms = 0.408 s; then multiply by the rate.")], tolerancia=0.03,
     dica_erro=L("São 51 consultas por pedido (a lista e mais 50), não 50. Multiplique 25 por 0,408.", "That's 51 queries per request (the list plus 50), not 50. Multiply 25 by 0.408.")),
   numero(L("O limitador novo usa token bucket por chave de API: capacidade 60, reposição 20 fichas por segundo. O balde está cheio e um cliente manda 150 pedidos no mesmo instante. Quantos recebem 429?", "The new limiter uses a per-API-key token bucket: capacity 60, refill 20 tokens per second. The bucket is full and a client sends 150 requests at the same instant. How many get a 429?"),
     90, L("O balde cheio tem 60 fichas: 60 passam e **90** recebem 429. A reposição de 20 por segundo não ajuda no mesmo instante; ela só define quanto o cliente pode mandar depois.", "The full bucket has 60 tokens: 60 go through and **90** get a 429. The refill of 20 per second doesn't help within the same instant; it only sets how much the client can send afterwards."),
     [L("Quantas fichas há no balde no instante zero?", "How many tokens are in the bucket at time zero?"), L("150 pedidos, 60 fichas.", "150 requests, 60 tokens.")], tolerancia=0.01,
     dica_erro=L("No mesmo instante não há reposição: só as 60 fichas do balde contam.", "Within the same instant there's no refill: only the bucket's 60 tokens count.")),
   numero(L("Logo depois, o balde está vazio e o cliente quer mandar mais 30 pedidos de uma vez. Com reposição de 20 fichas por segundo, que valor o portão deve pôr em `Retry-After`? (o cabeçalho só aceita segundos inteiros)", "Right after, the bucket is empty and the client wants to send 30 more requests at once. With a refill of 20 tokens per second, what value should the gate put in `Retry-After`? (the header only accepts whole seconds)"),
     2, L("30 fichas ÷ 20 por segundo = 1,5 s. `Retry-After` em segundos é um inteiro (RFC 9110), então arredonde **para cima**: **2**. Arredondar para baixo (1) faria o cliente voltar cedo e levar outro 429.", "30 tokens ÷ 20 per second = 1.5 s. `Retry-After` in seconds is an integer (RFC 9110), so round **up**: **2**. Rounding down (1) would make the client come back early and get another 429."),
     [L("Quanto tempo leva para juntar 30 fichas?", "How long does it take to collect 30 tokens?"), L("1,5 s, e o cabeçalho não aceita fração.", "1.5 s, and the header doesn't accept fractions.")], unidade="s", tolerancia=0.01,
     dica_erro=L("Divida 30 por 20 e arredonde para cima.", "Divide 30 by 20 and round up.")),
   bancada(L("Configure o limitador do portão para parar o script da colônia vizinha sem derrubar os outros 40 clientes.", "Configure the gate's limiter to stop the neighbouring colony's script without knocking out the other 40 clients."),
     [("escopo", L("Escopo do limite", "Limit scope"), [("global", L("um balde global para todos", "one global bucket for everyone")), ("chave", L("um balde por chave de API", "one bucket per API key"))]),
      ("balde", L("Balde (capacidade / reposição)", "Bucket (capacity / refill)"), [("pequeno", L("5 fichas / 1 por s", "5 tokens / 1 per s")), ("medio", L("60 fichas / 20 por s", "60 tokens / 20 per s")), ("enorme", L("5.000 fichas / 2.000 por s", "5,000 tokens / 2,000 per s"))]),
      ("resposta", L("Resposta ao estourar", "Response when exceeded"), [("503", L("503 Service Unavailable", "503 Service Unavailable")), ("429", L("429 sem cabeçalho extra", "429 with no extra header")), ("429ra", L("429 com Retry-After", "429 with Retry-After"))])],
     {"escopo": "global", "balde": "pequeno", "resposta": "503"},
     [teste(L("Script da vizinha a 3.000 pedidos/s", "Neighbour's script at 3,000 requests/s"), "GET /catalogo  × 3.000/s  (chave viz-09)\nGET /pedidos  × 2/s  (chave norte-01)",
        [caso({"escopo": "global"}, L("norte-01 ← 429/503 também: o balde global esvaziou com o tráfego da viz-09", "norte-01 ← 429/503 too: the global bucket was drained by viz-09's traffic"), False),
         caso({"balde": "enorme"}, L("viz-09 passa 2.000/s · banco a 100% · p99 de todos: 7 s", "viz-09 gets 2,000/s through · database at 100% · everyone's p99: 7 s"), False),
         caso({}, L("viz-09 limitada ao próprio balde · norte-01 ← 200 em 35 ms", "viz-09 limited to its own bucket · norte-01 ← 200 in 35 ms"), True)]),
      teste(L("App da Estação Norte abrindo a tela inicial", "Estação Norte's app opening its home screen"), "40 pedidos simultâneos, depois 5/s  (chave norte-01)",
        [caso({"balde": "pequeno"}, L("5 × 200, 35 × 429 · a tela abre pela metade", "5 × 200, 35 × 429 · the screen opens half-loaded"), False),
         caso({}, "40 × 200 · depois 5/s, todos 200", True)]),
      teste(L("Como o SDK do cliente reage", "How the client SDK reacts"), "Cliente estoura o limite e lê a resposta",
        [caso({"resposta": "429ra"}, L("429 · Retry-After: 2 → o SDK espera 2 s e repete uma vez · 200", "429 · Retry-After: 2 → the SDK waits 2 s and retries once · 200"), True),
         caso({"resposta": "429"}, L("429 sem prazo → o SDK repete a cada 50 ms: 1.200 pedidos inúteis em 1 min", "429 with no wait → the SDK retries every 50 ms: 1,200 pointless requests in 1 min"), False),
         caso({}, L("503 → o painel de status marca \"API fora do ar\" e o plantão é acordado", "503 → the status page shows \"API down\" and on-call gets woken up"), False)])],
     {"escopo": "chave", "balde": "medio", "resposta": "429ra"},
     L("O limite tem que ser **por chave**: um cliente abusivo esvazia só o próprio balde. O balde precisa caber a rajada legítima (40 pedidos) e segurar o ritmo que o banco aguenta. E o excesso é **429 com Retry-After**: 503 diz que o servidor está mal, e 429 sem prazo convida o cliente a martelar.", "The limit must be **per key**: an abusive client only drains its own bucket. The bucket must fit the legitimate burst (40 requests) and hold the rate the database can take. And the excess is a **429 with Retry-After**: 503 says the server is unwell, and a 429 without a wait invites the client to hammer away."),
     [L("Quem paga quando o balde é um só para todos?", "Who pays when there's one bucket for everyone?"), L("Por chave, balde que caiba 40 de rajada sem deixar 2.000/s passarem, e 429 com prazo.", "Per key, a bucket that fits a burst of 40 without letting 2,000/s through, and a 429 with a wait.")])],
  escolha(L("Para \"garantir que ninguém leia preço velho\", o Tico muda a escrita: primeiro apaga a chave no cache, depois grava no banco. Às 15:00 o preço muda e, até 15:05, o cache mostra o preço antigo. Por quê?", "To \"make sure nobody reads a stale price\", Tico changes the write: first delete the cache key, then write to the database. At 15:00 the price changes and, until 15:05, the cache shows the old price. Why?"),
     [(L("Entre apagar e gravar, uma leitura recarregou o preço antigo do banco no cache", "Between the delete and the write, a read reloaded the old price into the cache"), True,
       L("Isso: a janela é curta, mas com 2.000 leituras por segundo alguém sempre cai nela.", "Right: the window is short, but at 2,000 reads per second someone always lands in it.")),
      (L("O banco demora 5 minutos para confirmar uma transação desse tamanho em horário de pico", "The database takes 5 minutes to commit a transaction that size during peak hours"), False,
       L("Os 5 minutos são o TTL de 300 s da chave recarregada com o valor velho, não o tempo de confirmação.", "The 5 minutes are the 300 s TTL of the key reloaded with the old value, not the commit time.")),
      (L("O cache não aceita apagar uma chave que ainda tem TTL restante", "The cache won't delete a key that still has TTL remaining"), False,
       L("Apagar funcionou; o problema é o que entrou na chave logo depois.", "The delete worked; the problem is what went into the key right after."))],
     L("Apagar **antes** de gravar abre uma corrida: a leitura concorrente repõe o valor antigo, que fica até o TTL acabar. A ordem segura é gravar, confirmar e só então apagar. Apagar depois do commit fecha a janela maior, mas uma leitura lenta ainda pode regravar o valor antigo. Por isso o TTL continua sendo a rede de segurança, e chaves com versão (`catalogo:v42`) eliminam o problema.", "Deleting **before** writing opens a race: a concurrent read puts the old value back, and it stays until the TTL runs out. The safe order is write, commit and only then delete. Deleting after commit closes the larger window, but a slow read can still write the old value back. That's why the TTL remains the safety net, and versioned keys (`catalogo:v42`) remove the problem."),
     [L("O que uma leitura faz quando encontra o cache vazio?", "What does a read do when it finds the cache empty?"), L("Ela lê o banco, que ainda tem o preço antigo, e grava no cache.", "It reads the database, which still has the old price, and writes it to the cache.")]),
  L("Cache: apague **depois** de gravar e proteja a chave quente do estouro; limite: **por chave**, com **429 e Retry-After**.", "Caching: delete **after** writing and protect the hot key from stampedes; limits: **per key**, with **429 and Retry-After**."),
  [escolha(L("Um token bucket tem capacidade 100 e reposição 10 por segundo. O que essa configuração permite?", "A token bucket has capacity 100 and refills 10 per second. What does that allow?"),
     [(L("Rajada de 100 e depois 10 por segundo", "A burst of 100, then 10 per second"), True, L("Isso: capacidade é a rajada; reposição é o ritmo.", "Right: capacity is the burst; refill is the rate.")),
      (L("No máximo 10 pedidos por segundo, sempre", "At most 10 requests per second, always"), False, L("Ignora a rajada que o balde cheio permite.", "It ignores the burst a full bucket allows.")),
      (L("100 pedidos por segundo, sem limite de rajada", "100 requests per second, with no burst limit"), False, L("Troca capacidade por ritmo.", "It swaps capacity for rate."))],
     L("B = rajada, r = ritmo sustentado.", "B = burst, r = sustained rate."), [L("O que o balde cheio guarda?", "What does a full bucket hold?"), L("E com que velocidade ele enche?", "And how fast does it refill?")]),
   escolha(L("Um cliente passou do limite. Qual resposta é a certa?", "A client went over the limit. Which response is right?"),
     [(L("503 Service Unavailable", "503 Service Unavailable"), False, L("Diz que o servidor está indisponível, não que o cliente exagerou.", "It says the server is unavailable, not that the client overdid it.")),
      (L("403 Forbidden sem prazo", "403 Forbidden with no wait"), False, L("403 é falta de permissão, que não passa com o tempo.", "403 is a lack of permission, which doesn't pass with time.")),
      (L("429 com Retry-After", "429 with Retry-After"), True, L("Isso: diz o motivo e quando tentar de novo.", "Right: it gives the reason and when to try again."))],
     L("429 (RFC 6585) com `Retry-After`.", "429 (RFC 6585) with `Retry-After`."), [L("Qual status fala de pedidos demais?", "Which status is about too many requests?"), L("E qual cabeçalho diz quando voltar?", "And which header says when to come back?")])],
  resumo=L("Uma chave expirou e derrubou o banco, e um limitador global castigou todos os clientes por causa de um.", "A key expired and brought the database down, and a global limiter punished every client for one.")))

# ---------- m07c · Oficina (a pessoa escreve o código do portão) ----------
import hashlib as _hashlib, hmac as _hmac, json as _json

def _hmac_hex(segredo, texto):
    """o mesmo que ctx.hmacSha256Hex no motor da oficina"""
    return _hmac.new(segredo.encode(), texto.encode(), _hashlib.sha256).hexdigest()

def _etag(obj):
    """ETag forte do catálogo: 16 hex do HMAC "etag" sobre JSON.stringify(obj)"""
    return '"' + _hmac_hex("etag", _json.dumps(obj, separators=(",", ":"), ensure_ascii=False))[:16] + '"'

def _get(rota, cabecalhos=None):
    return {"metodo": "GET", "rota": rota, **({"cabecalhos": cabecalhos} if cabecalhos else {})}

_CAT41 = {"versao": 41, "itens": [{"id": "semente", "preco": 12}, {"id": "folha", "preco": 3}]}
_CAT42 = {"versao": 42, "itens": [{"id": "semente", "preco": 15}, {"id": "folha", "preco": 3}]}
_CONTAS = {"bia": {"nome": "Bia", "saldo": 318}, "caio": {"nome": "Caio", "saldo": 75}}
_D7 = {"catalogo": _CAT41, "contas": _CONTAS}
_E41, _E42 = _etag(_CAT41), _etag(_CAT42)

_M07C_ETAG_INICIAL = r"""function tratar(pedido, ctx) {
  // Hoje: tudo com cache público de 5 minutos (o deploy de segunda) e sem ETag.
  const cabecalhos = { "Cache-Control": "public, max-age=300" };
  if (pedido.metodo === "GET" && pedido.caminho === "/catalogo") {
    // TODO: ETag forte calculada do conteúdo; 304 quando If-None-Match bater
    return { status: 200, cabecalhos, corpo: ctx.dados.catalogo };
  }
  if (pedido.metodo === "GET" && pedido.caminho === "/conta") {
    const usuario = (pedido.cabecalhos.authorization || "").replace(/^Bearer /, "");
    return { status: 200, cabecalhos, corpo: ctx.dados.contas[usuario] };
  }
  return { status: 404 };
}
"""

_M07C_ETAG_SOLUCAO = r"""function etagDe(texto, ctx) {
  return '"' + ctx.hmacSha256Hex("etag", texto).slice(0, 16) + '"';
}

function tratar(pedido, ctx) {
  if (pedido.metodo === "GET" && pedido.caminho === "/catalogo") {
    const etag = etagDe(JSON.stringify(ctx.dados.catalogo), ctx);
    const cabecalhos = { "Cache-Control": "public, max-age=60", ETag: etag };
    // If-None-Match: lista separada por vírgula, ou *; comparação fraca (ignora W/)
    const pedidas = (pedido.cabecalhos["if-none-match"] || "")
      .split(",").map((e) => e.trim().replace(/^W\//, "")).filter(Boolean);
    if (pedidas.includes("*") || pedidas.includes(etag)) {
      return { status: 304, cabecalhos };
    }
    return { status: 200, cabecalhos: { ...cabecalhos, "Content-Type": "application/json" }, corpo: ctx.dados.catalogo };
  }
  if (pedido.metodo === "GET" && pedido.caminho === "/conta") {
    const usuario = (pedido.cabecalhos.authorization || "").replace(/^Bearer /, "");
    const conta = ctx.dados.contas[usuario];
    if (!conta) return { status: 401, cabecalhos: { "Cache-Control": "no-store", "WWW-Authenticate": "Bearer" } };
    return { status: 200, cabecalhos: { "Cache-Control": "no-store" }, corpo: conta };
  }
  return { status: 404 };
}
"""

def _chave(k):
    return {"metodo": "GET", "rota": "/catalogo", "cabecalhos": {"X-API-Key": k}}

_OK = {"status": 200}
def _r429(s):
    return {"status": 429, "cabecalhos": {"Retry-After": str(s)}}

_M07C_BALDE_INICIAL = r"""const LIMITE_GLOBAL = 5; // pedidos por segundo, somando TODOS os clientes

function tratar(pedido, ctx) {
  const segundo = Math.floor(ctx.agora() / 1000);
  const janela = (ctx.dados.janela ??= { segundo, usados: 0 });
  if (janela.segundo !== segundo) { janela.segundo = segundo; janela.usados = 0; }
  // TODO: um balde por X-API-Key (capacidade 5, reposição 0,5 ficha/s), 429 com Retry-After
  if (janela.usados >= LIMITE_GLOBAL) return { status: 503, corpo: { erro: "portão ocupado" } };
  janela.usados++;
  return { status: 200, corpo: { ok: true } };
}
"""

_M07C_BALDE_SOLUCAO = r"""const CAPACIDADE = 5;   // a rajada
const REPOSICAO = 0.5;  // fichas por segundo (30 por minuto)

function tratar(pedido, ctx) {
  const chave = pedido.cabecalhos["x-api-key"];
  if (!chave) return { status: 401, corpo: { title: "Falta X-API-Key", status: 401 } };

  const baldes = (ctx.dados.baldes ??= {});
  const agora = ctx.agora();
  const balde = baldes[chave] ?? { fichas: CAPACIDADE, ultimo: agora };
  // reposição preguiçosa: o que pingou desde a última conta, sem passar da capacidade
  balde.fichas = Math.min(CAPACIDADE, balde.fichas + ((agora - balde.ultimo) / 1000) * REPOSICAO);
  balde.ultimo = agora;
  baldes[chave] = balde;

  if (balde.fichas >= 1) {
    balde.fichas -= 1;
    return { status: 200, corpo: { ok: true } };
  }
  const espera = Math.ceil((1 - balde.fichas) / REPOSICAO); // segundos inteiros até a próxima ficha
  return {
    status: 429,
    cabecalhos: { "Retry-After": String(espera), "Content-Type": "application/problem+json" },
    corpo: { type: "about:blank", title: "Too Many Requests", status: 429, detail: `Tente de novo em ${espera} s.` },
  };
}
"""

_D7T = {"banco": {"semente": {"preco": 12}, "folha": {"preco": 3}}, "cache": {}, "leiturasBanco": 0}

_M07C_TRANSF_INICIAL = r"""function lerBanco(ctx, id) {
  ctx.dados.leiturasBanco++; // cada chamada é uma consulta ao jardim de fungo
  return ctx.dados.banco[id];
}

function tratar(pedido, ctx) {
  const id = pedido.caminho.split("/")[2];
  if (pedido.metodo === "GET") {
    if (ctx.dados.cache[id]) return { status: 200, cabecalhos: { "X-Cache": "HIT" }, corpo: ctx.dados.cache[id] };
    const valor = lerBanco(ctx, id);
    ctx.dados.cache[id] = valor; // TODO: validade de 30 s
    return { status: 200, cabecalhos: { "X-Cache": "MISS" }, corpo: valor };
  }
  if (pedido.metodo === "PUT") {
    ctx.dados.banco[id] = { preco: pedido.corpo.preco };
    // TODO: e a cópia no cache?
    return { status: 204 };
  }
  return { status: 405 };
}
"""

_M07C_TRANSF_SOLUCAO = r"""const TTL_MS = 30 * 1000;

function lerBanco(ctx, id) {
  ctx.dados.leiturasBanco++;
  return ctx.dados.banco[id];
}

function tratar(pedido, ctx) {
  const id = pedido.caminho.split("/")[2];
  if (pedido.metodo === "GET") {
    const guardado = ctx.dados.cache[id];
    if (guardado && guardado.expiraEm > ctx.agora()) {
      return { status: 200, cabecalhos: { "X-Cache": "HIT" }, corpo: guardado.valor };
    }
    const valor = lerBanco(ctx, id);
    if (!valor) return { status: 404 };
    ctx.dados.cache[id] = { valor, expiraEm: ctx.agora() + TTL_MS };
    return { status: 200, cabecalhos: { "X-Cache": "MISS" }, corpo: valor };
  }
  if (pedido.metodo === "PUT") {
    ctx.dados.banco[id] = { preco: pedido.corpo.preco }; // grava primeiro...
    delete ctx.dados.cache[id];                         // ...depois apaga só esta chave
    return { status: 204 };
  }
  return { status: 405, cabecalhos: { Allow: "GET, PUT" } };
}
"""

def _preco(id):
    return _get(f"/precos/{id}")

def _put_preco(id, preco):
    return {"metodo": "PUT", "rota": f"/precos/{id}", "corpo": {"preco": preco}}

def _hit(preco):
    return {"status": 200, "cabecalhos": {"X-Cache": "HIT"}, "campos": {"preco": preco}}

def _miss(preco):
    return {"status": 200, "cabecalhos": {"X-Cache": "MISS"}, "campos": {"preco": preco}}

M.append(missao("m07c", 7, L("A oficina do portão", "The gate workshop"), "ruth",
  L("Quarta, 08:30. Os incidentes da semana viraram post-mortem, e a Dona Ruth não quer mais configuração solta: \"Quem entende de cache e de limite escreve o código.\" Ela entrega três tarefas para o portão. O catálogo, revalidado 12.000 vezes por minuto e sem mudança em 95% delas, precisa responder 304 de verdade. `GET /conta` não pode cair em cache nenhum. E o limitador global, que devolvia 503 aos 41 clientes, dá lugar a um balde por chave de API. Os testes dela rodam com relógio simulado: nada de `setTimeout`.",
    "Wednesday, 08:30. The week's incidents have become a post-mortem, and Dona Ruth wants no more loose configuration: \"Whoever understands caching and limits writes the code.\" She hands over three tasks for the gate. The catalogue, revalidated 12,000 times a minute and unchanged 95% of the time, must really reply 304. `GET /conta` must not land in any cache. And the global limiter, which returned 503 to all 41 clients, gives way to one bucket per API key. Her tests run on a simulated clock: no `setTimeout`."),
  L("Um **ETag forte** identifica os bytes exatos de uma representação. Calcule-o a partir do conteúdo (um hash), e não de um contador ou da hora, para que todas as réplicas cheguem ao mesmo valor. Em `If-None-Match` o cliente pode mandar uma lista ou `*`, e a comparação é **fraca** (RFC 9110): `W/\"abc\"` casa com `\"abc\"`. O 304 vai **sem corpo**, mas repete `ETag` e `Cache-Control`, que renovam a cópia guardada. Um token bucket não precisa de timer: guarde as fichas e o instante da última conta e, a cada pedido, reponha `segundos decorridos × taxa`, com teto na capacidade (**reposição preguiçosa**). Pedido recusado não gasta ficha, e o `Retry-After` é o tempo até a próxima ficha inteira, em segundos inteiros, arredondado para cima.",
    "A **strong ETag** identifies the exact bytes of a representation. Compute it from the content (a hash), not from a counter or the time, so every replica arrives at the same value. In `If-None-Match` the client may send a list or `*`, and the comparison is **weak** (RFC 9110): `W/\"abc\"` matches `\"abc\"`. The 304 goes **without a body**, but repeats `ETag` and `Cache-Control`, which refresh the stored copy. A token bucket needs no timer: store the tokens and the moment of the last calculation and, on each request, add `seconds elapsed × rate`, capped at the capacity (**lazy refill**). A rejected request spends no token, and `Retry-After` is the time until the next whole token, in whole seconds, rounded up."),
  [termo(L("ETag forte e fraca", "Strong and weak ETag"), L("A forte (`\"abc\"`) promete bytes idênticos; a fraca (`W/\"abc\"`) promete só conteúdo equivalente.", "A strong one (`\"abc\"`) promises identical bytes; a weak one (`W/\"abc\"`) promises only equivalent content.")),
   termo(L("Pedido condicional", "Conditional request"), L("Pedido com `If-None-Match` (ou `If-Match`): a origem decide a resposta comparando a ETag que o cliente tem com a atual.", "A request with `If-None-Match` (or `If-Match`): the origin decides the response by comparing the client's ETag with the current one.")),
   termo(L("Reposição preguiçosa", "Lazy refill"), L("O balde não enche sozinho: as fichas são recalculadas na hora do pedido, pelo tempo que passou desde a última conta.", "The bucket doesn't fill by itself: tokens are recalculated when a request arrives, from the time elapsed since the last calculation."))],
  [oficina(L("Escreva o portão do catálogo e da conta. `GET /catalogo` devolve `ctx.dados.catalogo` com `Cache-Control: public, max-age=60` e um **ETag forte** calculado assim: `'\"' + ctx.hmacSha256Hex(\"etag\", JSON.stringify(ctx.dados.catalogo)).slice(0, 16) + '\"'` (o motor não tem SHA-256 puro; o HMAC com a chave fixa `\"etag\"` faz o papel do hash). Se `If-None-Match` casar (lista separada por vírgula, `*`, comparação fraca), responda **304 sem corpo**, com `ETag` e `Cache-Control`. `GET /conta` lê o usuário de `Authorization: Bearer <nome>`, devolve `ctx.dados.contas[nome]` e nunca vai para cache: `Cache-Control: no-store`.",
            "Write the gate for the catalogue and the account. `GET /catalogo` returns `ctx.dados.catalogo` with `Cache-Control: public, max-age=60` and a **strong ETag** computed like this: `'\"' + ctx.hmacSha256Hex(\"etag\", JSON.stringify(ctx.dados.catalogo)).slice(0, 16) + '\"'` (the engine has no plain SHA-256; the HMAC with the fixed key `\"etag\"` stands in for the hash). If `If-None-Match` matches (comma-separated list, `*`, weak comparison), reply **304 with no body**, with `ETag` and `Cache-Control`. `GET /conta` reads the user from `Authorization: Bearer <name>`, returns `ctx.dados.contas[name]` and never goes into a cache: `Cache-Control: no-store`."),
     _M07C_ETAG_INICIAL,
     [{"nome": L("Primeira visita: 200, ETag forte e cache público de 60 s", "First visit: 200, strong ETag and 60 s public cache"), "dados": _D7,
       "passos": [passo(_get("/catalogo"), {"status": 200, "cabecalhos": {"Cache-Control": "public, max-age=60", "ETag": _E41}, "campos": {"versao": 41}})]},
      {"nome": L("Revalidação sem mudança: 304 sem corpo", "Revalidation with no change: 304 with no body"), "dados": _D7,
       "passos": [passo(_get("/catalogo", {"If-None-Match": _E41}), {"status": 304, "cabecalhos": {"ETag": _E41, "Cache-Control": "public, max-age=60"}, "naoTem": ["versao", "itens"]})]},
      {"nome": L("O preço mudou: a ETag antiga leva ao corpo novo", "The price changed: the old ETag gets the new body"), "dados": {"catalogo": _CAT42, "contas": _CONTAS},
       "passos": [passo(_get("/catalogo", {"If-None-Match": _E41}), {"status": 200, "cabecalhos": {"ETag": _E42}, "campos": {"versao": 42, "itens.0.preco": 15}})]},
      {"nome": L("If-None-Match com lista e ETag fraca", "If-None-Match with a list and a weak ETag"), "dados": _D7,
       "passos": [passo(_get("/catalogo", {"If-None-Match": '"v40-velha", W/' + _E41}), {"status": 304, "naoTem": ["versao"]})]},
      {"nome": L("Conta pessoal: no-store e o dado da própria pessoa", "Personal account: no-store and the person's own data"), "dados": _D7,
       "passos": [passo(_get("/conta", {"Authorization": "Bearer bia"}), {"status": 200, "cabecalhos": {"Cache-Control": "no-store"}, "campos": {"nome": "Bia"}}),
                  passo(_get("/conta", {"Authorization": "Bearer caio"}), {"status": 200, "cabecalhos": {"Cache-Control": "no-store"}, "campos": {"nome": "Caio", "saldo": 75}})]}],
     _M07C_ETAG_SOLUCAO,
     L("A ETag sai do **conteúdo**: duas réplicas com o mesmo catálogo dão o mesmo valor, e qualquer mudança de preço gera outro. O `If-None-Match` é uma lista com comparação fraca, então `W/` é descartado antes de comparar; `*` casa com qualquer versão. O 304 repete `ETag` e `Cache-Control` para o cache renovar a validade da cópia que já tem, e não leva corpo: é aí que os 4.560 MB por minuto viram 228. Na conta, `no-store` e nada de `public`: foi assim que a Bia apareceu para o Caio.",
       "The ETag comes from the **content**: two replicas with the same catalogue give the same value, and any price change produces another. `If-None-Match` is a list with weak comparison, so `W/` is dropped before comparing; `*` matches any version. The 304 repeats `ETag` and `Cache-Control` so the cache can renew the copy it already has, and carries no body: that's where 4,560 MB a minute becomes 228. On the account, `no-store` and no `public`: that's how Bia showed up for Caio."),
     [L("Onde você calcula a ETag, e o que acontece com ela quando um preço muda?", "Where do you compute the ETag, and what happens to it when a price changes?"),
      L("Separe `If-None-Match` por vírgula, tire espaços e o prefixo `W/` de cada item, e procure a ETag atual (ou `*`) na lista.", "Split `If-None-Match` on commas, trim each item and strip the `W/` prefix, then look for the current ETag (or `*`) in the list.")],
     contexto=troca(L("Revalidação que a CDN Cobertura faz a cada minuto", "Revalidation the Cobertura CDN does every minute"),
       "GET /catalogo\nIf-None-Match: " + _E41 + "\n\nHTTP/1.1 304 Not Modified\nETag: " + _E41 + "\nCache-Control: public, max-age=60")),
   escolha(L("Com o 304 funcionando, a Ada liga gzip na origem. O catálogo sai cru (380 KB) ou comprimido (60 KB), com `Vary: Accept-Encoding` e **a mesma** ETag forte nas duas versões. A Dona Ruth reprova o deploy. Por quê?",
             "With the 304 working, Ada turns on gzip at the origin. The catalogue goes out plain (380 KB) or compressed (60 KB), with `Vary: Accept-Encoding` and **the same** strong ETag on both. Dona Ruth rejects the deploy. Why?"),
     [(L("Está certo assim: o JSON é o mesmo, e a ETag forte identifica o conteúdo, não os bytes", "It's fine: the JSON is the same, and a strong ETag identifies content, not bytes"), False,
       L("É o engano comum. A ETag forte promete bytes idênticos da representação, e gzip muda os bytes.", "That's the common mistake. A strong ETag promises identical bytes of the representation, and gzip changes the bytes.")),
      (L("Com gzip, a ETag forte precisa mudar por codificação, ou virar fraca", "With gzip, the strong ETag must differ per coding, or become weak"), True,
       L("Isso: `\"9c1e…-gzip\"` para a comprimida, ou `W/\"9c1e…\"` nas duas.", "Right: `\"9c1e…-gzip\"` for the compressed one, or `W/\"9c1e…\"` on both.")),
      (L("ETag não combina com `Content-Encoding`; com gzip, use só `Last-Modified`", "ETag doesn't go with `Content-Encoding`; with gzip, use only `Last-Modified`"), False,
       L("ETag funciona com qualquer codificação; `Last-Modified` tem resolução de 1 s e é mais fraco.", "ETag works with any coding; `Last-Modified` has 1 s resolution and is weaker."))],
     L("Pela RFC 9110, a codificação de conteúdo faz parte da representação: a versão gzip e a crua são representações diferentes, e uma ETag forte igual nas duas mente. Isso quebra pedidos de faixa (`Range` com `If-Range`), que podem juntar pedaços de bytes de uma com a outra. Servidores conhecidos resolvem dos dois jeitos: o Apache acrescenta `-gzip` à ETag, e o nginx enfraquece a ETag (`W/`) quando comprime na hora.",
       "Under RFC 9110, the content coding is part of the representation: the gzip version and the plain one are different representations, and an identical strong ETag on both is a lie. It breaks range requests (`Range` with `If-Range`), which can splice byte chunks from one onto the other. Well-known servers solve it both ways: Apache appends `-gzip` to the ETag, and nginx weakens the ETag (`W/`) when it compresses on the fly."),
     [L("O que exatamente uma ETag forte promete sobre a resposta?", "What exactly does a strong ETag promise about the response?"),
      L("380 KB crus e 60 KB comprimidos são os mesmos bytes?", "Are 380 KB plain and 60 KB compressed the same bytes?")]),
   oficina(L("Agora o limitador. Troque o limite global por um **token bucket por `X-API-Key`**: capacidade **5** e reposição **0,5 ficha por segundo**, guardado em `ctx.dados.baldes`. Sem a chave, 401. Use `ctx.agora()` (ms) e a reposição preguiçosa; o balde de uma chave nova começa cheio. Com ficha: 200. Sem ficha: **429** com `Retry-After` em segundos inteiros até a próxima ficha (arredonde para cima), e o pedido recusado **não** gasta ficha.",
            "Now the limiter. Replace the global limit with a **token bucket per `X-API-Key`**: capacity **5** and refill **0.5 tokens per second**, kept in `ctx.dados.baldes`. With no key, 401. Use `ctx.agora()` (ms) and lazy refill; a new key's bucket starts full. With a token: 200. With no token: **429** with `Retry-After` in whole seconds until the next token (round up), and a rejected request does **not** spend a token."),
     _M07C_BALDE_INICIAL,
     [{"nome": L("Rajada de 5 passa; a 6ª recebe 429 com Retry-After: 2", "A burst of 5 passes; the 6th gets 429 with Retry-After: 2"),
       "passos": [passo(_chave("leste"), _OK) for _ in range(5)] + [passo(_chave("leste"), {**_r429(2), "campos": {"status": 429}})]},
      {"nome": L("O script de uma colônia não castiga as outras", "One colony's script doesn't punish the others"),
       "passos": [passo(_chave("vizinha"), _OK) for _ in range(5)] + [passo(_chave("vizinha"), _r429(2)), passo(_chave("leste"), _OK), passo(_chave("norte"), _OK)]},
      {"nome": L("Reposição contínua pelo relógio, e Retry-After do que falta", "Continuous refill by the clock, and Retry-After for what's missing"),
       "passos": [passo(_chave("leste"), _OK) for _ in range(5)] + [passo(_chave("leste"), _r429(1), avancar=1.5),
                  passo(_chave("leste"), _OK, avancar=2.5), passo(_chave("leste"), _OK), passo(_chave("leste"), _r429(2))]},
      {"nome": L("Pedido recusado não gasta ficha", "A rejected request spends no token"),
       "passos": [passo(_chave("leste"), _OK) for _ in range(5)] + [passo(_chave("leste"), _r429(2)) for _ in range(3)] + [passo(_chave("leste"), _OK, avancar=2)]},
      {"nome": L("Depois de muito tempo parado, o balde não passa de 5", "After a long idle spell, the bucket holds no more than 5"),
       "passos": [passo(_chave("leste"), _OK) for _ in range(5)] + [passo(_chave("leste"), _OK, avancar=100)] + [passo(_chave("leste"), _OK) for _ in range(4)] + [passo(_chave("leste"), _r429(2))]}],
     _M07C_BALDE_SOLUCAO,
     L("Cada chave tem o seu balde, então o script da colônia vizinha esvazia só o dele. As fichas são recalculadas a cada pedido: `min(5, fichas + segundos × 0,5)`. Depois de 1,5 s, o balde vazio tem 0,75 ficha: falta 0,25, que leva 0,5 s, e `Retry-After` vira **1** (o cabeçalho só aceita inteiros, e arredondar para baixo daria 0, convidando o cliente a voltar cedo demais). Se o 429 gastasse ficha, o saldo ficaria negativo e um cliente que insiste nunca mais sairia do castigo. O `min` com a capacidade é o que impede uma madrugada parada de virar uma rajada de 50.",
       "Each key has its own bucket, so the neighbouring colony's script only empties its own. Tokens are recalculated on each request: `min(5, tokens + seconds × 0.5)`. After 1.5 s, the empty bucket has 0.75 tokens: 0.25 is missing, which takes 0.5 s, and `Retry-After` becomes **1** (the header only takes whole numbers, and rounding down would give 0, inviting the client back too soon). If a 429 spent a token, the balance would go negative and a client that keeps trying would never get out. The `min` with the capacity is what stops a quiet night from turning into a burst of 50."),
     [L("O que você precisa guardar por chave para saber quantas fichas ela tem agora, sem timer?", "What do you need to store per key to know how many tokens it has now, with no timer?"),
      L("`fichas = Math.min(5, fichas + (agora - ultimo) / 1000 * 0.5)`; se `fichas >= 1`, gaste uma; senão, `Math.ceil((1 - fichas) / 0.5)`.", "`fichas = Math.min(5, fichas + (agora - ultimo) / 1000 * 0.5)`; if `fichas >= 1`, spend one; otherwise `Math.ceil((1 - fichas) / 0.5)`.")],
     contexto=troca(L("O que a colônia vizinha deve ver", "What the neighbouring colony should see"),
       "GET /catalogo\nX-API-Key: vizinha\n\nHTTP/1.1 429 Too Many Requests\nRetry-After: 2\nContent-Type: application/problem+json\n\n{\"title\":\"Too Many Requests\",\"status\":429}"))],
  oficina(L("Caso novo: o preço por produto. `GET /precos/<id>` usa **cache-aside** em `ctx.dados.cache`, com validade de **30 s** (`ctx.agora()`), e responde `X-Cache: HIT` ou `MISS`. Toda ida ao banco passa por `lerBanco` (o teste conta). `PUT /precos/<id>` grava no banco, apaga **só a chave daquele produto** e responde 204. Produto que não existe: 404.",
          "New case: price per product. `GET /precos/<id>` uses **cache-aside** in `ctx.dados.cache`, valid for **30 s** (`ctx.agora()`), and replies `X-Cache: HIT` or `MISS`. Every trip to the database goes through `lerBanco` (the test counts them). `PUT /precos/<id>` writes to the database, deletes **only that product's key** and replies 204. A product that doesn't exist: 404."),
    _M07C_TRANSF_INICIAL,
    [{"nome": L("A segunda leitura vem do cache", "The second read comes from the cache"), "dados": _D7T,
      "passos": [passo(_preco("semente"), _miss(12)), passo(_preco("semente"), {**_hit(12), "dados": {"leiturasBanco": 1}})]},
     {"nome": L("Mudou o preço: a próxima leitura já vê o novo", "Price changed: the next read sees the new one"), "dados": _D7T,
      "passos": [passo(_preco("semente"), _miss(12)), passo(_put_preco("semente", 15), {"status": 204}), passo(_preco("semente"), _miss(15))]},
     {"nome": L("Validade de 30 s", "30 s lifetime"), "dados": _D7T,
      "passos": [passo(_preco("semente"), _miss(12)), passo(_preco("semente"), _hit(12), avancar=29),
                 passo(_preco("semente"), {**_miss(12), "dados": {"leiturasBanco": 2}}, avancar=2)]},
     {"nome": L("Mudar a folha não derruba o cache da semente", "Changing the leaf doesn't wipe the seed's cache"), "dados": _D7T,
      "passos": [passo(_preco("semente"), _miss(12)), passo(_put_preco("folha", 4), {"status": 204}), passo(_preco("semente"), _hit(12)), passo(_preco("folha"), _miss(4))]}],
    _M07C_TRANSF_SOLUCAO,
    L("Na leitura: cache válido serve; vencido ou ausente vai ao banco e grava com `expiraEm = agora + 30 s`. Na escrita: banco primeiro, depois `delete` da chave daquele produto. Apagar antes de gravar deixaria uma leitura no meio repor o preço velho; limpar o cache inteiro a cada PUT jogaria 2.000 leituras por segundo no banco por causa de um produto. Em produção, a chave quente ainda pede proteção contra estouro (um só recarrega, ou servir o velho enquanto recarrega).",
      "On read: a valid cache entry is served; expired or missing goes to the database and is stored with `expiraEm = now + 30 s`. On write: database first, then `delete` that product's key. Deleting before writing would let a read in between put the old price back; clearing the whole cache on every PUT would throw 2,000 reads a second at the database because of one product. In production, the hot key still needs stampede protection (a single reloader, or serving the stale value while reloading)."),
    [L("O que precisa ficar guardado junto com o valor para você saber se ele ainda vale?", "What has to be stored alongside the value so you know whether it's still valid?"),
     L("`ctx.dados.cache[id] = { valor, expiraEm: ctx.agora() + 30000 }`; no PUT, `delete ctx.dados.cache[id]` depois de gravar.", "`ctx.dados.cache[id] = { valor, expiraEm: ctx.agora() + 30000 }`; on PUT, `delete ctx.dados.cache[id]` after writing.")]),
  L("ETag do conteúdo e 304 sem corpo para o que é público, `no-store` para o que é pessoal, e um balde **por chave** que se repõe pelo relógio.", "ETag from the content and a bodyless 304 for what's public, `no-store` for what's personal, and a bucket **per key** that refills by the clock."),
  [escolha(L("O cliente manda `If-None-Match: W/\"7a1f\"` e a ETag atual é `\"7a1f\"`. O que o portão responde?", "The client sends `If-None-Match: W/\"7a1f\"` and the current ETag is `\"7a1f\"`. What does the gate reply?"),
     [(L("200 com o corpo, porque fraca não casa com forte", "200 with the body, because weak doesn't match strong"), False, L("Em `If-None-Match` a comparação é fraca: o `W/` é ignorado.", "In `If-None-Match` the comparison is weak: the `W/` is ignored.")),
      (L("304 sem corpo", "304 with no body"), True, L("Isso: comparação fraca, mesma etiqueta.", "Right: weak comparison, same tag.")),
      (L("412 Precondition Failed", "412 Precondition Failed"), False, L("412 é para `If-Match` que falha numa escrita, não para revalidação.", "412 is for a failed `If-Match` on a write, not for revalidation."))],
     L("`If-None-Match` usa comparação fraca: casou, 304.", "`If-None-Match` uses weak comparison: a match means 304."),
     [L("Que tipo de comparação o `If-None-Match` usa?", "What kind of comparison does `If-None-Match` use?"), L("Tirando o `W/`, as etiquetas são iguais?", "Dropping the `W/`, are the tags equal?")]),
   escolha(L("Balde vazio, reposição 0,5 ficha/s, e 1,5 s se passaram. Qual `Retry-After`?", "Empty bucket, refill 0.5 tokens/s, and 1.5 s have passed. Which `Retry-After`?"),
     [(L("0, porque falta menos de 1 s", "0, because less than 1 s is missing"), False, L("Arredondar para baixo manda o cliente voltar antes da ficha existir.", "Rounding down sends the client back before the token exists.")),
      (L("2, o tempo de uma ficha inteira", "2, the time for one whole token"), False, L("Ignora os 0,75 que já pingaram.", "It ignores the 0.75 that has already trickled in.")),
      (L("1", "1"), True, L("Isso: faltam 0,25 ficha = 0,5 s, arredondado para cima.", "Right: 0.25 tokens missing = 0.5 s, rounded up."))],
     L("Fichas = 0,75; falta 0,25; 0,25 ÷ 0,5 = 0,5 s → **1**.", "Tokens = 0.75; 0.25 missing; 0.25 ÷ 0.5 = 0.5 s → **1**."),
     [L("Quantas fichas pingaram em 1,5 s?", "How many tokens trickled in over 1.5 s?"), L("Quanto falta para 1, e em quanto tempo isso pinga?", "How much is missing to reach 1, and how long does that take?")])],
  resumo=L("O portão precisa de 304 de verdade no catálogo, nenhum cache na conta e um limite por cliente, escritos em código.", "The gate needs a real 304 on the catalogue, no caching on the account and a per-client limit, written in code."),
  oficina=True))

# ======================= Mundo 8 · Async =======================
M.append(missao("m08a", 8, L("O relatório que chegou três vezes", "The report that arrived three times"), "ruth",
  L("Gerar o relatório de estoque leva uns 4 minutos (p99: 6 min). Antes, `POST /relatorios/estoque` esperava o PDF ficar pronto, o gateway cortava em 30 s com 504 e o cliente repetia. A equipe passou o trabalho para a fila de tarefas. Agora, às 03:10, a colônia Leste recebeu **três** e-mails com o mesmo relatório, e o log mostra o job j-881 em três workers diferentes. A fila usa tempo de visibilidade de 30 s, o padrão.",
    "Generating the stock report takes about 4 minutes (p99: 6 min). Before, `POST /relatorios/estoque` waited for the PDF to be ready, the gateway cut it off at 30 s with a 504 and the client retried. The team moved the work to the task queue. Now, at 03:10, the Leste colony received **three** emails with the same report, and the log shows job j-881 on three different workers. The queue uses a 30 s visibility timeout, the default."),
  L("Trabalho demorado não cabe num pedido HTTP: a API grava o job, responde **202 Accepted** e aponta um recurso de status (comumente no `Location`), que o cliente consulta. Quase toda fila entrega **pelo menos uma vez**: quando um worker recebe a mensagem, ela fica **invisível** pelo tempo de visibilidade; se o worker não confirmar (**ack**) dentro desse prazo, ela volta para a fila e outro worker a pega. Confirmar ao **terminar**, e não ao receber, garante que nada se perde se o worker morrer. O preço é que a mesma mensagem pode ser processada duas vezes, então o worker tem que ser **idempotente**. E o tempo de visibilidade precisa cobrir o job, com folga, ou ser estendido enquanto ele roda.",
    "Long-running work doesn't fit inside an HTTP request: the API records the job, replies **202 Accepted** and points to a status resource (commonly in `Location`), which the client polls. Almost every queue delivers **at least once**: when a worker receives a message, it becomes **invisible** for the visibility timeout; if the worker doesn't acknowledge it (**ack**) within that time, it goes back on the queue and another worker picks it up. Acking when **finished**, not on receipt, ensures nothing is lost if the worker dies. The price is that the same message may be processed twice, so the worker must be **idempotent**. And the visibility timeout must cover the job, with margin, or be extended while it runs."),
  [termo(L("202 Accepted", "202 Accepted"), L("O pedido foi aceito para processamento, que ainda não terminou.", "The request was accepted for processing, which hasn't finished yet.")),
   termo(L("Tempo de visibilidade", "Visibility timeout"), L("Quanto tempo a mensagem fica escondida dos outros workers depois de entregue.", "How long a message stays hidden from other workers after delivery.")),
   termo(L("Pelo menos uma vez", "At-least-once"), L("Garantia de que a mensagem não se perde, ao custo de poder chegar repetida.", "A guarantee that the message isn't lost, at the cost of possibly arriving twice."))],
  [escolha(L("Qual resposta `POST /relatorios/estoque` deve dar agora que o trabalho vai para a fila?", "What response should `POST /relatorios/estoque` give now that the work goes to the queue?"),
     [(L("201 Created com o link do PDF, que vai existir em alguns minutos", "201 Created with the PDF link, which will exist in a few minutes"), False,
       L("201 diz que o recurso já existe. O cliente baixaria um link que dá 404 por 4 minutos.", "201 says the resource already exists. The client would fetch a link that 404s for 4 minutes.")),
      (L("202 Accepted e `Location: /relatorios/jobs/j-881` para acompanhar", "202 Accepted and `Location: /relatorios/jobs/j-881` to follow up"), True,
       L("Isso: aceito, ainda não pronto, e com um lugar para consultar o andamento.", "Right: accepted, not yet ready, and with somewhere to check progress.")),
      (L("200 OK com corpo vazio, e o cliente recebe o PDF por e-mail", "200 OK with an empty body, and the client gets the PDF by email"), False,
       L("200 diz que terminou. E sem um status para consultar, o cliente não sabe se falhou.", "200 says it's done. And with no status to check, the client can't tell if it failed."))],
     L("**202** é a resposta para trabalho aceito e não concluído. O corpo e o `Location` apontam um recurso de status, como `{\"estado\":\"na_fila\"}`, que o cliente consulta até virar `concluido` com o link do resultado.", "**202** is the response for accepted, unfinished work. The body and `Location` point to a status resource, such as `{\"estado\":\"na_fila\"}`, which the client polls until it becomes `concluido` with the result link."),
     [L("O PDF já existe no momento da resposta?", "Does the PDF exist at the time of the response?"), L("Existe um status para \"aceito, mas ainda não feito\".", "There's a status for \"accepted, but not done yet\".")]),
   ordenar(L("Ponha em ordem a vida de uma mensagem na fila quando tudo dá certo.", "Put in order a message's life on the queue when everything goes right."),
     [L("A API publica o job j-881 na fila", "The API publishes job j-881 to the queue"),
      L("Um worker recebe a mensagem, que fica invisível para os outros", "A worker receives the message, which becomes invisible to the others"),
      L("O worker gera o PDF e grava o resultado", "The worker generates the PDF and stores the result"),
      L("O worker confirma (ack) a mensagem", "The worker acknowledges (acks) the message"),
      L("A fila apaga a mensagem de vez", "The queue deletes the message for good")],
     L("O ack vem **depois** do trabalho feito e gravado. Até o ack, a fila considera a mensagem pendente e a devolve se o prazo de visibilidade acabar.", "The ack comes **after** the work is done and stored. Until the ack, the queue treats the message as pending and returns it if the visibility timeout ends."),
     [L("A fila só esquece a mensagem quando alguém confirma.", "The queue only forgets the message when someone confirms it."), L("Publicar, receber, trabalhar, confirmar, apagar.", "Publish, receive, work, ack, delete.")]),
   numero(L("A Dona Ruth reconstrói a linha do tempo. O job leva 240 s e a visibilidade é de 30 s. Toda vez que a mensagem reaparece, um worker livre a pega (e o prazo de 30 s recomeça). Contando a primeira, quantas vezes a mensagem é entregue antes de t = 240 s, quando o primeiro worker termina?", "Dona Ruth rebuilds the timeline. The job takes 240 s and visibility is 30 s. Every time the message reappears, a free worker grabs it (and the 30 s clock restarts). Counting the first, how many times is the message delivered before t = 240 s, when the first worker finishes?"),
     8, L("Entregas em t = 0, 30, 60, 90, 120, 150, 180 e 210 s: **8**, e os 8 geram o mesmo relatório. Pior: em 240 s o ack do primeiro falha, porque em filas com recibo, como o SQS, o recibo vale só para o último recebimento; acks de quem recebeu antes falham. No log, com só 3 workers, todos ficaram ocupados até as 03:14 e depois pegaram outros jobs; quem apagou a mensagem foi o worker-3, dono do recibo mais recente, às 03:15. Por isso foram 3 e-mails.", "Deliveries at t = 0, 30, 60, 90, 120, 150, 180 and 210 s: **8**, and all 8 generate the same report. Worse: at 240 s the first one's ack fails, because on queues with receipts, such as SQS, the receipt is only valid for the latest receive; acks from earlier receivers fail. In the log, with only 3 workers, all were busy until 03:14 and then took other jobs; the message was deleted by worker-3, holder of the latest receipt, at 03:15. That's why there were 3 emails."),
     [L("A mensagem reaparece a cada 30 s enquanto ninguém confirma.", "The message reappears every 30 s while nobody acks."), L("Conte 0, 30, 60… até antes de 240.", "Count 0, 30, 60… up to just before 240.")], tolerancia=0.01,
     dica_erro=L("Não esqueça a entrega em t = 0; a de t = 240 já não conta.", "Don't forget the delivery at t = 0; the one at t = 240 doesn't count."),
     contexto=troca(L("Log dos workers", "Worker log"), "03:10:00 worker-1 recebeu j-881 (visível de novo às 03:10:30)\n03:10:30 worker-2 recebeu j-881 (receive_count=2)\n03:11:00 worker-3 recebeu j-881 (receive_count=3)\n03:14:00 worker-1 j-881 concluído · e-mail enviado · ack falhou: recibo expirado\n03:14:01 worker-1 recebeu j-884\n03:14:30 worker-2 j-881 concluído · e-mail enviado · ack falhou: recibo expirado\n03:14:31 worker-2 recebeu j-885\n03:15:00 worker-3 j-881 concluído · e-mail enviado · ack (recibo mais recente)")),
   escolha(L("Três propostas para o tempo de visibilidade. Qual a Dona Ruth aprova?", "Three proposals for the visibility timeout. Which does Dona Ruth approve?"),
     [(L("12 horas, assim nenhum job jamais reaparece no meio do processamento", "12 hours, so no job ever reappears halfway through processing"), False,
       L("Se o worker morrer no minuto 2, o job fica escondido por 12 horas antes de alguém tentar de novo.", "If the worker dies at minute 2, the job stays hidden for 12 hours before anyone retries.")),
      (L("Confirmar logo ao receber e deixar os 30 s de visibilidade como estão", "Ack right on receipt and leave the 30 s visibility timeout as it is"), False,
       L("Acaba a duplicação, mas um worker que morre no meio perde o job para sempre.", "It ends the duplication, but a worker that dies midway loses the job forever.")),
      (L("10 min, acima do p99 de 6 min, ou estender o prazo durante o job", "10 min, above the 6 min p99, or extend it during the job"), True,
       L("Isso: cobre o job com folga e, se o worker morrer, o job volta em minutos.", "Right: it covers the job with margin and, if the worker dies, the job returns within minutes."))],
     L("O prazo de visibilidade é um equilíbrio: **maior que o job** (p99 com folga) para não duplicar, e **curto o bastante** para um job abandonado voltar logo. Para jobs de duração variável, o worker estende o prazo enquanto trabalha (heartbeat).", "The visibility timeout is a balance: **longer than the job** (p99 with margin) so it doesn't duplicate, and **short enough** that an abandoned job comes back quickly. For jobs of variable length, the worker extends the timeout while working (a heartbeat)."),
     [L("O que acontece em cada proposta se o worker morrer no minuto 2?", "What happens under each proposal if the worker dies at minute 2?"), L("O prazo precisa passar do p99, mas não por horas.", "The timeout must exceed the p99, but not by hours.")]),
   classificar(L("O worker do relatório faz estas operações. Quais já são idempotentes (repetir não muda o resultado) e quais precisam de proteção?", "The report worker performs these operations. Which are already idempotent (repeating doesn't change the result) and which need protection?"),
     [("idem", L("Já idempotente", "Already idempotent")), ("proteger", L("Precisa de proteção", "Needs protection"))],
     [(L("Gravar o PDF em `relatorios/j-881.pdf`, sobrescrevendo", "Write the PDF to `relatorios/j-881.pdf`, overwriting"), "idem"),
      (L("Marcar o job j-881 como `concluido`", "Mark job j-881 as `concluido`"), "idem"),
      (L("Enviar o e-mail com o link para a colônia Leste", "Send the email with the link to the Leste colony"), "proteger"),
      (L("Debitar 5 créditos de relatório da conta da colônia", "Debit 5 report credits from the colony's account"), "proteger"),
      (L("Acrescentar uma linha no extrato de cobrança", "Append a line to the billing statement"), "proteger")],
     L("Sobrescrever o mesmo arquivo e marcar o mesmo estado dão o mesmo resultado na segunda vez. Enviar, debitar e acrescentar **somam** efeitos: precisam de uma marca por job (\"e-mail de j-881 já enviado\") para a repetição pular. Para débito e extrato, a marca vai na mesma transação. Para e-mail, que é externo, use a chave de idempotência do provedor ou uma outbox: entre enviar e marcar ainda há uma janela.", "Overwriting the same file and setting the same state give the same result the second time. Sending, debiting and appending **add up** effects: they need a per-job marker (\"email for j-881 already sent\") so a repeat skips them. For the debit and the statement line, the marker goes in the same transaction. For email, which is external, use the provider's idempotency key or an outbox: there's still a window between sending and marking."),
     [L("Se rodar duas vezes, o mundo fica igual ou com algo a mais?", "If it runs twice, is the world the same or does it have something extra?"), L("Dois e-mails, dois débitos e duas linhas são \"algo a mais\".", "Two emails, two debits and two lines are \"something extra\".")]),
   bancada(L("Ajuste a API e o worker do relatório para passar nos quatro testes de incidente da Dona Ruth.", "Set up the report API and worker to pass Dona Ruth's four incident tests."),
     [("api", L("Resposta de POST /relatorios/estoque", "Response to POST /relatorios/estoque"), [("sync", L("200 depois de gerar o PDF", "200 after generating the PDF")), ("202", L("202 + Location do status", "202 + status Location"))]),
      ("vis", L("Tempo de visibilidade", "Visibility timeout"), [("30s", L("30 s", "30 s")), ("10min", L("10 min", "10 min")), ("12h", L("12 h", "12 h"))]),
      ("ack", L("Quando confirmar", "When to ack"), [("receber", L("ao receber", "on receipt")), ("terminar", L("ao terminar", "when finished"))]),
      ("idem", L("Efeitos do worker", "Worker side effects"), [("sem", L("executar sempre", "always run")), ("marca", L("pular se o job já marcou o efeito", "skip if the job already recorded the effect"))])],
     {"api": "sync", "vis": "30s", "ack": "terminar", "idem": "sem"},
     [teste(L("Cliente atrás do gateway (corte em 30 s)", "Client behind the gateway (30 s cut-off)"), "POST /relatorios/estoque\nIdempotency-Key: leste-0312",
        [caso({"api": "202"}, "202 Accepted · Location: /relatorios/jobs/j-881 · {\"estado\":\"na_fila\"}  (em 45 ms)", True),
         caso({}, L("504 Gateway Timeout em 30 s · o cliente repete · dois jobs gerados", "504 Gateway Timeout at 30 s · the client retries · two jobs generated"), False)]),
      teste(L("Job normal de 4 minutos", "Normal 4-minute job"), "j-881 recebido às 03:10:00",
        [caso({"ack": "receber"}, L("Uma entrega · concluído às 03:14:00", "One delivery · finished at 03:14:00"), True),
         caso({"vis": "30s", "idem": "sem"}, L("Entregue a worker-1, worker-2, worker-3 · 3 e-mails para a Leste", "Delivered to worker-1, worker-2, worker-3 · 3 emails to Leste"), False),
         caso({"vis": "30s"}, L("Entregue 3 vezes · efeitos pulados nas repetições, mas 3 workers ocupados 4 min cada", "Delivered 3 times · effects skipped on repeats, but 3 workers busy 4 min each"), False),
         caso({}, L("Uma entrega · concluído às 03:14:00 · ack", "One delivery · finished at 03:14:00 · ack"), True)]),
      teste(L("Worker morre no minuto 2 (deploy)", "Worker dies at minute 2 (deploy)"), "worker-1 recebe j-882 às 04:00 e é encerrado às 04:02",
        [caso({"ack": "receber"}, L("j-882 já confirmado ao receber · sumiu da fila · relatório nunca gerado", "j-882 already acked on receipt · gone from the queue · report never generated"), False),
         caso({"vis": "12h"}, L("j-882 invisível até 16:00 · cliente espera 12 h por um relatório de 4 min", "j-882 invisible until 16:00 · client waits 12 h for a 4-minute report"), False),
         caso({}, L("j-882 reaparece e outro worker conclui · relatório entregue", "j-882 reappears and another worker finishes it · report delivered"), True)]),
      teste(L("Ack perdido na rede", "Ack lost on the network"), "worker-2 conclui j-883, envia e-mail, ack não chega · a fila reentrega",
        [caso({"idem": "marca"}, L("Reentrega: \"e-mail de j-883 já enviado\" → pula · ack", "Redelivery: \"email for j-883 already sent\" → skip · ack"), True),
         caso({"ack": "receber"}, L("Ack foi no recebimento, não há reentrega", "Ack was on receipt, there's no redelivery"), True),
         caso({}, L("Reentrega: segundo e-mail e segundo débito de 5 créditos", "Redelivery: second email and second debit of 5 credits"), False)])],
     {"api": "202", "vis": "10min", "ack": "terminar", "idem": "marca"},
     L("**202** tira o trabalho do pedido HTTP. Confirmar **ao terminar** não perde job; visibilidade de **10 min** cobre o p99 sem prender um job abandonado por horas; e o worker **idempotente** absorve a reentrega que \"pelo menos uma vez\" sempre vai trazer. Confirmar ao receber parece resolver a duplicação, mas perde o job no primeiro deploy.", "**202** takes the work out of the HTTP request. Acking **when finished** loses no jobs; a **10 min** visibility covers the p99 without trapping an abandoned job for hours; and an **idempotent** worker absorbs the redelivery that \"at least once\" will always bring. Acking on receipt seems to fix duplication, but loses the job at the first deploy."),
     [L("Leia o teste do worker que morre: qual configuração perde o job, e qual o esconde demais?", "Read the dying-worker test: which setting loses the job, and which hides it too long?"), L("202, 10 min, ao terminar, e a marca por job para a reentrega.", "202, 10 min, when finished, and the per-job marker for redelivery.")])],
  escolha(L("O cliente consulta `GET /relatorios/jobs/j-881` e o relatório já ficou pronto. O que a API deve responder?", "The client polls `GET /relatorios/jobs/j-881` and the report is already done. What should the API respond?"),
     [(L("404 Not Found, porque o job terminou e a mensagem saiu da fila de tarefas", "404 Not Found, because the job finished and its message left the task queue"), False,
       L("O status é um recurso da API, não a mensagem da fila. Ele continua existindo depois do fim.", "The status is an API resource, not the queue message. It keeps existing after the end.")),
      (L("200 com `\"estado\":\"concluido\"` e o link do resultado, ou 303 para ele", "200 with `\"estado\":\"concluido\"` and the result link, or a 303 to it"), True,
       L("Isso: o cliente para de consultar e segue o link.", "Right: the client stops polling and follows the link.")),
      (L("202 Accepted de novo, até o cliente baixar o PDF", "202 Accepted again, until the client downloads the PDF"), False,
       L("202 diz \"ainda processando\"; o cliente ficaria consultando para sempre.", "202 says \"still processing\"; the client would poll forever."))],
     L("O recurso de status vive mais que a mensagem: mostra `na_fila`, `processando`, `concluido` (com link) ou `falhou` (com o problema). Quando conclui, 200 com o link ou 303 See Other para o resultado.", "The status resource outlives the message: it shows `na_fila`, `processando`, `concluido` (with a link) or `falhou` (with the problem). When it finishes, a 200 with the link or a 303 See Other to the result."),
     [L("O recurso de status é a mesma coisa que a mensagem na fila?", "Is the status resource the same thing as the queue message?"), L("O cliente precisa de um sinal de fim e de onde está o resultado.", "The client needs an end signal and the result's location.")]),
  L("Fila entrega **pelo menos uma vez**: confirme ao terminar, dê visibilidade maior que o job e faça o worker **idempotente**.", "Queues deliver **at least once**: ack when finished, give visibility longer than the job and make the worker **idempotent**."),
  [escolha(L("O job leva 4 minutos e a visibilidade é de 30 s. O que acontece?", "The job takes 4 minutes and visibility is 30 s. What happens?"),
     [(L("A fila espera o job acabar", "The queue waits for the job to finish"), False, L("A fila não sabe quanto o job leva; ela só conta o prazo.", "The queue doesn't know how long the job takes; it only counts the timeout.")),
      (L("Outros workers pegam o mesmo job", "Other workers pick up the same job"), True, L("Isso: ele reaparece a cada 30 s.", "Right: it reappears every 30 s.")),
      (L("O job é apagado aos 30 s", "The job is deleted at 30 s"), False, L("Sem ack, a mensagem volta; não é apagada.", "Without an ack, the message returns; it isn't deleted."))],
     L("Sem ack no prazo, a mensagem volta para a fila.", "Without an ack in time, the message goes back on the queue."), [L("O que a fila faz quando o prazo acaba?", "What does the queue do when the timeout ends?"), L("Ela devolve a mensagem.", "It returns the message.")])],
  resumo=L("Um job de 4 minutos numa fila com visibilidade de 30 s foi processado três vezes.", "A 4-minute job on a queue with a 30 s visibility timeout was processed three times.")))

M.append(missao("m08b", 8, L("A fila que não esvazia", "The queue that won't drain"), "ada",
  L("Quinta, 14:02: a API de pagamentos da Estação Sul cai por 3 minutos, com 10.000 jobs de cobrança na fila. Os workers repetem na hora, em laço. Às 14:05 a Sul volta e recebe 40.000 pedidos no primeiro segundo; cai de novo. Enquanto isso, o job #77120 (cartão vencido, 422) já foi tentado 1.900 vezes, e o job #80001 derruba o worker toda vez que é lido. E o time de estoque reclama: às vezes o pedido existe no banco, mas o evento `pedido.criado` nunca saiu.",
    "Thursday, 14:02: Estação Sul's payments API goes down for 3 minutes, with 10,000 charge jobs on the queue. The workers retry immediately, in a loop. At 14:05 Sul comes back and gets 40,000 requests in the first second; it goes down again. Meanwhile, job #77120 (expired card, 422) has been tried 1,900 times, and job #80001 crashes the worker every time it's read. And the stock team complains: sometimes the order exists in the database, but the `pedido.criado` event never went out."),
  L("Só vale repetir erro **transitório** (timeout, 503, 502, 429 respeitando o `Retry-After`); erro **permanente** (400, 422, cartão vencido) vai dar o mesmo resultado sempre. A espera cresce em **backoff exponencial** (base × 2ⁿ, com teto) e leva **jitter**, um sorteio que desencontra os clientes; no \"jitter total\", espera-se um valor aleatório entre 0 e o limite. Depois de um **máximo de tentativas**, a mensagem vai para a **dead letter queue**, onde alguém a examina e, depois de corrigir a causa, faz o **redrive** de volta. Uma mensagem que sempre derruba o worker é uma **poison message**: sem limite, ela trava a fila. E gravar no banco e publicar na fila são duas escritas que podem falhar separadas; o padrão **outbox** grava o evento numa tabela na **mesma transação** e um processo separado o publica. Se o parceiro está fora, pare de consumir (disjuntor ou pausa da fila) em vez de queimar tentativas; o mundo 11 volta ao disjuntor em detalhe.",
    "Only **transient** errors are worth retrying (timeout, 503, 502, 429 honouring `Retry-After`); a **permanent** error (400, 422, expired card) will give the same result every time. The wait grows by **exponential backoff** (base × 2ⁿ, with a cap) and gets **jitter**, a random draw that spreads clients apart; with \"full jitter\", you wait a random value between 0 and the limit. After a **maximum number of attempts**, the message goes to the **dead letter queue**, where someone examines it and, after fixing the cause, **redrives** it back. A message that always crashes the worker is a **poison message**: with no limit, it jams the queue. And writing to the database and publishing to the queue are two writes that can fail separately; the **outbox** pattern writes the event to a table in the **same transaction** and a separate process publishes it. If the partner is down, stop consuming (breaker or queue pause) rather than burning attempts; world 11 comes back to the circuit breaker in detail."),
  [termo(L("Backoff exponencial com jitter", "Exponential backoff with jitter"), L("Esperas que dobram a cada tentativa, sorteadas para os clientes não voltarem juntos.", "Waits that double with each attempt, randomised so clients don't come back together.")),
   termo(L("Dead letter queue", "Dead letter queue"), L("Fila separada para mensagens que esgotaram as tentativas, à espera de análise.", "A separate queue for messages that ran out of attempts, awaiting analysis.")),
   termo(L("Outbox", "Outbox"), L("Tabela de eventos gravada na mesma transação do dado, publicada depois por outro processo.", "A table of events written in the same transaction as the data, published later by another process."))],
  [classificar(L("A Ada separa as respostas da Estação Sul. Quais o worker deve repetir?", "Ada sorts Estação Sul's responses. Which should the worker retry?"),
     [("repetir", L("Repetir com backoff", "Retry with backoff")), ("parar", L("Não repetir", "Don't retry"))],
     [(L("503 Service Unavailable", "503 Service Unavailable"), "repetir"),
      (L("Timeout depois de 10 s, com a Idempotency-Key do job", "Timeout after 10 s, with the job's Idempotency-Key"), "repetir"),
      (L("429 Too Many Requests com Retry-After: 20", "429 Too Many Requests with Retry-After: 20"), "repetir"),
      (L("422 · cartão vencido", "422 · expired card"), "parar"),
      (L("400 · campo `valor` ausente", "400 · `valor` field missing"), "parar"),
      (L("502 Bad Gateway", "502 Bad Gateway"), "repetir")],
     L("Transitório = pode dar certo daqui a pouco: indisponível, timeout, gateway, limite (esperando o `Retry-After`). Permanente = o pedido em si está errado: repetir 1.900 vezes um 422 só gasta a cota e enche o log. Esse vai direto para falha (ou DLQ) com o motivo. E timeout não quer dizer que a cobrança não aconteceu: repetir POST só é seguro com a mesma chave de idempotência em todas as tentativas.", "Transient = may work in a moment: unavailable, timeout, gateway, rate limit (waiting for `Retry-After`). Permanent = the request itself is wrong: retrying a 422 1,900 times just burns quota and floods the log. That one goes straight to failure (or the DLQ) with the reason. And a timeout doesn't mean the charge didn't happen: retrying a POST is only safe with the same idempotency key on every attempt."),
     [L("Se você mandar exatamente o mesmo pedido daqui a 1 minuto, pode dar certo?", "If you send exactly the same request in 1 minute, could it work?"), L("Cartão vencido continua vencido; servidor fora do ar pode voltar.", "An expired card stays expired; a server that's down may come back.")]),
   numero(L("A política nova: base 2 s, multiplicador 2, sem teto, 6 tentativas no total (a original e mais 5). Sem jitter, quantos segundos de espera somam até a última tentativa?", "The new policy: base 2 s, multiplier 2, no cap, 6 attempts in total (the original plus 5). Without jitter, how many seconds of waiting add up before the last attempt?"),
     62, L("As 5 esperas são 2, 4, 8, 16 e 32 s: soma **62 s**. Com jitter total, cada espera é sorteada entre 0 e esse valor, e a média cai para a metade, 31 s.", "The 5 waits are 2, 4, 8, 16 and 32 s: total **62 s**. With full jitter, each wait is drawn between 0 and that value, and the average halves to 31 s."),
     [L("6 tentativas têm quantas esperas entre elas?", "How many waits sit between 6 attempts?"), L("2 + 4 + 8 + 16 + 32.", "2 + 4 + 8 + 16 + 32.")], unidade="s", tolerancia=0.01,
     dica_erro=L("São 5 esperas, não 6: a primeira tentativa não espera.", "There are 5 waits, not 6: the first attempt doesn't wait.")),
   escolha(L("Com backoff exponencial **sem** jitter, o gráfico da Estação Sul mostra isto. O que está errado?", "With exponential backoff **without** jitter, Estação Sul's graph shows this. What's wrong?"),
     [(L("O multiplicador 2 é baixo; com 10 as ondas ficariam mais espaçadas", "A multiplier of 2 is too low; with 10 the waves would be further apart"), False,
       L("Espaçaria as ondas, mas cada uma ainda traria os 10.000 juntos.", "It would space out the waves, but each would still bring all 10,000 together.")),
      (L("Falharam juntos e esperam o mesmo tempo, então voltam juntos", "They failed together and wait the same time, so they return together"), True,
       L("Isso: o backoff sozinho só adia a onda. O jitter espalha os 10.000 pela janela.", "Right: backoff alone only postpones the wave. Jitter spreads the 10,000 across the window.")),
      (L("Faltou limitar os workers a um por vez enquanto a Sul se recupera", "The workers should have been limited to one at a time while Sul recovers"), False,
       L("Um worker só esvaziaria a fila em horas. O problema é o sincronismo, não o paralelismo.", "A single worker would take hours to drain the queue. The problem is synchrony, not parallelism."))],
     L("Falhas simultâneas com esperas determinísticas geram **ondas sincronizadas**: 10.000 em 14:05:02, de novo em :06, :14… O **jitter** sorteia a espera (por exemplo, entre 0 e 2ⁿ × base) e transforma o pico num fluxo espalhado.", "Simultaneous failures with deterministic waits produce **synchronised waves**: 10,000 at 14:05:02, again at :06, :14… **Jitter** randomises the wait (for example, between 0 and 2ⁿ × base) and turns the spike into a spread-out flow."),
     [L("Os 10.000 jobs falharam no mesmo segundo. Quando cada um volta?", "The 10,000 jobs failed in the same second. When does each come back?"), L("Mesmo instante de falha + mesma espera = mesmo instante de volta.", "Same failure time + same wait = same return time.")],
     contexto=troca(L("Pedidos recebidos pela Estação Sul", "Requests received by Estação Sul"), "14:05:00  ▏ 120\n14:05:02  █████████████████████ 10.000\n14:05:04  ▏ 80\n14:05:06  ████████████████████ 9.700\n14:05:10  ▏ 60\n14:05:14  ███████████████████ 9.400")),
   escolha(L("Com máximo de 6 tentativas, 312 mensagens foram para a dead letter queue. A causa era um bug no worker com nomes de colônia acentuados, corrigido na versão 2.3.1. O que fazer agora?", "With a maximum of 6 attempts, 312 messages went to the dead letter queue. The cause was a worker bug with accented colony names, fixed in version 2.3.1. What now?"),
     [(L("Apagar a DLQ: as mensagens já falharam 6 vezes e estão velhas", "Purge the DLQ: the messages have already failed 6 times and are old"), False,
       L("São 312 cobranças reais. A DLQ existe justamente para não perdê-las.", "These are 312 real charges. The DLQ exists precisely so they aren't lost.")),
      (L("Implantar a 2.3.1 e fazer o redrive das 312 para a fila principal", "Deploy 2.3.1 and redrive the 312 to the main queue"), True,
       L("Isso: com a causa corrigida, elas passam; e o worker idempotente aguenta alguma que já tinha ido em parte.", "Right: with the cause fixed, they go through; and the idempotent worker copes with any that had partly gone through.")),
      (L("Fazer o redrive já, antes do deploy, para não atrasar mais as cobranças", "Redrive now, before the deploy, so the charges aren't delayed further"), False,
       L("Sem a correção, as 312 falham mais 6 vezes cada e voltam para a DLQ.", "Without the fix, the 312 fail 6 more times each and return to the DLQ."))],
     L("DLQ é a sala de espera do que falhou de vez: **alarme** quando chega algo, **análise** da causa, **correção** e só então **redrive**. Mensagens que não têm conserto (o 422 do cartão vencido) viram falha registrada para o cliente, não ficam na DLQ para sempre.", "The DLQ is the waiting room for what failed for good: an **alert** when something arrives, **analysis** of the cause, a **fix** and only then a **redrive**. Messages that can't be fixed (the expired-card 422) become a recorded failure for the customer, not permanent DLQ residents."),
     [L("O que muda entre a última tentativa e agora?", "What has changed between the last attempt and now?"), L("Primeiro a correção, depois o redrive.", "First the fix, then the redrive.")]),
   escolha(L("O time de estoque mostra a linha do tempo do pedido #4630. O que aconteceu, e qual é a correção?", "The stock team shows the timeline for order #4630. What happened, and what's the fix?"),
     [(L("Escrita dupla sem atomicidade: use uma outbox na mesma transação do pedido", "Non-atomic dual write: use an outbox in the same transaction as the order"), True,
       L("Isso: o evento passa a existir se, e só se, o pedido existir; um processo à parte publica e repete até conseguir.", "Right: the event exists if, and only if, the order exists; a separate process publishes and retries until it succeeds.")),
      (L("Publique o evento antes de gravar o pedido no banco, assim ele nunca se perde", "Publish the event before writing the order to the database, so it's never lost"), False,
       L("Troca um problema por outro: se a transação falhar depois, o estoque recebe um pedido que não existe.", "It swaps one problem for another: if the transaction fails afterwards, stock gets an order that doesn't exist.")),
      (L("Repita a publicação 3 vezes dentro do mesmo pedido HTTP", "Retry the publish 3 times within the same HTTP request"), False,
       L("Ajuda num soluço, mas se o processo morrer entre o commit e a publicação, o evento some do mesmo jeito.", "It helps with a blip, but if the process dies between commit and publish, the event still vanishes."))],
     L("Duas escritas em dois sistemas não são atômicas: qualquer ordem deixa uma janela de perda ou de evento fantasma. A **outbox** junta o dado e o evento numa só transação; o relay publica (pelo menos uma vez) e marca como publicado. O consumidor deduplica pelo id do evento.", "Two writes to two systems aren't atomic: either order leaves a window for loss or a phantom event. The **outbox** puts the data and the event in a single transaction; the relay publishes (at least once) and marks it as published. The consumer deduplicates by event id."),
     [L("Quantas escritas há, e em quantos sistemas?", "How many writes are there, and in how many systems?"), L("Faça as duas virarem uma só transação no banco.", "Make the two become a single database transaction.")],
     contexto=troca(L("Log do portão", "Gate log"), "15:41:07.120 POST /pedidos → BEGIN\n15:41:07.134 INSERT pedido #4630 · COMMIT ok\n15:41:07.135 publicar pedido.criado #4630 → fila\n15:41:07.136 ERRO conexão com a fila recusada (fila reiniciando)\n15:41:07.137 201 Created · pedido #4630\n(nenhum evento pedido.criado #4630 no consumidor de estoque)")),
   bancada(L("Monte a política de novas tentativas do worker de cobrança para passar nos quatro casos da semana. Escolha também a Idempotency-Key que cada tentativa leva à Estação Sul.", "Build the charge worker's retry policy to pass this week's four cases. Also choose the Idempotency-Key each attempt sends to Estação Sul."),
     [("quais", L("O que repetir", "What to retry"), [("todos", L("qualquer erro", "any error")), ("transit", L("só 5xx, 429 e timeout", "only 5xx, 429 and timeout")), ("nenhum", L("nada", "nothing"))]),
      ("espera", L("Espera entre tentativas", "Wait between attempts"), [("imediata", L("imediata", "immediate")), ("exp", L("exponencial sem jitter", "exponential without jitter")), ("jitter", L("exponencial com jitter total", "exponential with full jitter"))]),
      ("limite", L("Depois do limite", "After the limit"), [("infinito", L("sem limite, tenta para sempre", "no limit, retry forever")), ("descartar", L("6 tentativas e descartar", "6 attempts, then discard")), ("dlq", L("6 tentativas e mandar para a DLQ", "6 attempts, then send to the DLQ"))]),
      ("chave", L("Idempotency-Key nas tentativas", "Idempotency-Key on the attempts"), [("nova", L("uma chave nova a cada tentativa", "a fresh key on every attempt")), ("job", L("a mesma chave em todas: o id do job", "the same key on all of them: the job id"))])],
     {"quais": "todos", "espera": "imediata", "limite": "infinito", "chave": "nova"},
     [teste(L("Cartão vencido", "Expired card"), "job #77120 → Estação Sul responde 422 cartão vencido",
        [caso({"quais": "todos", "limite": "infinito"}, L("1.900 tentativas e contando · cota da Sul esgotada", "1,900 attempts and counting · Sul's quota exhausted"), False),
         caso({"quais": "todos"}, L("6 tentativas com o mesmo 422 · cota gasta à toa", "6 attempts with the same 422 · quota wasted"), False),
         caso({}, L("1 tentativa · job marcado como falhou: cartão vencido · cliente avisado", "1 attempt · job marked failed: expired card · customer notified"), True)]),
      teste(L("A Sul fica fora 3 minutos", "Sul is down for 3 minutes"), "10.000 jobs recebem 503 entre 14:02 e 14:05",
        [caso({"quais": "nenhum"}, L("10.000 cobranças marcadas como falhas por um soluço de 3 min", "10,000 charges marked failed over a 3-minute blip"), False),
         caso({"espera": "imediata"}, L("40.000 pedidos no 1º segundo da volta · a Sul cai de novo", "40,000 requests in the first second back · Sul goes down again"), False),
         caso({"espera": "exp"}, L("Ondas de 10.000 em 14:05:02, :06, :14 · a Sul oscila", "Waves of 10,000 at 14:05:02, :06, :14 · Sul wobbles"), False),
         caso({}, L("Retorno espalhado, ~400 pedidos/s · fila esvaziada às 14:06", "Spread-out return, ~400 requests/s · queue drained by 14:06"), True)]),
      teste(L("Job envenenado", "Poison job"), "job #80001 → a Sul responde 500 sempre para este corpo",
        [caso({"quais": "nenhum"}, L("1 tentativa e falha · ninguém investiga", "1 attempt and fails · nobody investigates"), False),
         caso({"limite": "infinito"}, L("#80001 volta à fila sem fim · ocupa um worker 24 h por dia", "#80001 returns to the queue endlessly · ties up a worker 24 hours a day"), False),
         caso({"limite": "descartar"}, L("6 tentativas e some · cobrança perdida sem alarme", "6 attempts and it vanishes · charge lost with no alert"), False),
         caso({}, L("6 tentativas → DLQ · alarme no plantão · redrive depois da correção", "6 attempts → DLQ · on-call alerted · redrive after the fix"), True)]),
      teste(L("Timeout isolado", "One-off timeout"), "job #81500 → timeout de 10 s (a Sul cobrou, mas a resposta se perdeu)\nnova tentativa 4 s depois",
        [caso({"quais": "nenhum"}, L("Cobrança marcada como falha por um timeout · o cliente foi cobrado e o pedido diz que não", "Charge marked failed over a timeout · the customer was charged and the order says otherwise"), False),
         caso({"chave": "nova"}, L("201 Created na 2ª tentativa · cobranças #C-81500 e #C-81501: o cliente pagou duas vezes", "201 Created on the 2nd attempt · charges #C-81500 and #C-81501: the customer paid twice"), False),
         caso({}, L("201 Created · a Sul reconhece a chave j-81500 e devolve a cobrança #C-81500 já feita", "201 Created · Sul recognises key j-81500 and returns the charge #C-81500 already made"), True)])],
     {"quais": "transit", "espera": "jitter", "limite": "dlq", "chave": "job"},
     L("Repita **só o transitório**, com **backoff exponencial e jitter** para não criar ondas, e um **limite** que manda o resto para a **DLQ**, onde tem alarme e redrive. Repetir tudo martela um 422 para sempre; não repetir nada transforma um soluço de 3 minutos em 10.000 cobranças perdidas. E toda tentativa leva **a mesma Idempotency-Key** (o id do job): o timeout esconde a resposta, não o efeito.", "Retry **only transient** errors, with **exponential backoff and jitter** to avoid waves, and a **limit** that sends the rest to the **DLQ**, where there's an alert and a redrive. Retrying everything hammers a 422 forever; retrying nothing turns a 3-minute blip into 10,000 lost charges. And every attempt carries **the same Idempotency-Key** (the job id): a timeout hides the response, not the effect."),
     [L("Para cada teste, pergunte: devia repetir? Quando? E até quando?", "For each test, ask: should it retry? When? And until when?"), L("Só transitório, jitter total, DLQ no fim e a chave do job em todas as tentativas.", "Only transient, full jitter, the DLQ at the end and the job's key on every attempt.")],
     contexto=nota(L("Repetir POST só é seguro com a mesma chave de idempotência em todas as tentativas.", "Retrying a POST is only safe with the same idempotency key on every attempt.")))],
  ordenar(L("A equipe vai implantar a outbox. Ponha em ordem o caminho de um pedido até o evento chegar ao estoque.", "The team is rolling out the outbox. Put in order an order's path until the event reaches stock."),
     [L("Abrir a transação", "Open the transaction"),
      L("Gravar o pedido #4630 e a linha `pedido.criado` na outbox", "Write order #4630 and the `pedido.criado` row to the outbox"),
      L("Confirmar a transação e responder 201", "Commit the transaction and reply 201"),
      L("O relay lê as linhas ainda não publicadas e publica na fila", "The relay reads unpublished rows and publishes them to the queue"),
      L("O relay marca a linha como publicada", "The relay marks the row as published"),
      L("O consumidor de estoque descarta o id de evento que já processou", "The stock consumer discards any event id it has already processed")],
     L("Pedido e evento nascem juntos ou não nascem. O relay pode morrer entre publicar e marcar, e aí publica de novo: por isso a outbox é **pelo menos uma vez**, e o consumidor precisa deduplicar.", "The order and the event are born together or not at all. The relay may die between publishing and marking, and then publishes again: that's why the outbox is **at least once**, and the consumer must deduplicate."),
     [L("O que fica dentro da transação e o que fica fora?", "What goes inside the transaction and what stays outside?"), L("Dentro: pedido e linha da outbox. Fora: publicar, marcar e deduplicar.", "Inside: the order and the outbox row. Outside: publish, mark and deduplicate.")]),
  L("Repita só o **transitório**, com **backoff e jitter** e um limite que leva à **DLQ**; e grave evento e dado na **mesma transação**.", "Retry only **transient** errors, with **backoff and jitter** and a limit that leads to the **DLQ**; and write event and data in the **same transaction**."),
  [escolha(L("Uma API responde 422. O worker deve repetir?", "An API replies 422. Should the worker retry?"),
     [(L("Sim, com backoff exponencial", "Yes, with exponential backoff"), False, L("O mesmo pedido vai dar o mesmo 422.", "The same request will give the same 422.")),
      (L("Sim, mas só uma vez", "Yes, but only once"), False, L("Nem uma: o conteúdo é que está errado.", "Not even once: the content is what's wrong.")),
      (L("Não: é erro permanente", "No: it's a permanent error"), True, L("Isso: registre a falha com o motivo.", "Right: record the failure with the reason."))],
     L("4xx de conteúdo é permanente; 5xx, 429 e timeout são transitórios.", "Content 4xx is permanent; 5xx, 429 and timeouts are transient."), [L("Repetir muda alguma coisa no pedido?", "Does retrying change anything in the request?"), L("O problema está no conteúdo.", "The problem is in the content.")]),
   escolha(L("Para que serve o jitter no backoff?", "What is jitter in backoff for?"),
     [(L("Desencontrar quem falhou junto", "Spreading out retrying clients"), True, L("Isso: evita ondas sincronizadas.", "Right: it avoids synchronised waves.")),
      (L("Reduzir o número total de tentativas", "Reducing the total number of attempts"), False, L("O número de tentativas é o mesmo.", "The number of attempts is the same.")),
      (L("Fazer a primeira espera ser mais longa", "Making the first wait longer"), False, L("O jitter sorteia, não alonga.", "Jitter randomises, it doesn't lengthen."))],
     L("Jitter quebra o sincronismo.", "Jitter breaks synchrony."), [L("O que acontece se todos esperam o mesmo tempo?", "What happens if everyone waits the same time?"), L("Voltam todos juntos.", "They all come back together.")])],
  resumo=L("Repetições em laço derrubaram o parceiro duas vezes, um erro permanente foi repetido 1.900 vezes e eventos sumiram entre o banco e a fila.", "Looping retries brought the partner down twice, a permanent error was retried 1,900 times and events vanished between the database and the queue.")))

# ---------- m08c · Oficina (a pessoa escreve a API assíncrona, o worker e a política) ----------
def _post(rota, corpo):
    return {"metodo": "POST", "rota": rota, "corpo": corpo}

_M08C_202_INICIAL = r"""function gerarPdf(colonia) {
  // na vida real leva uns 4 minutos (p99: 6 min)
  return `relatorio-${colonia}.pdf`;
}

function tratar(pedido, ctx) {
  if (pedido.metodo === "POST" && pedido.caminho === "/relatorios/estoque") {
    // O gateway corta em 30 s: isto vira 504, e o cliente repete.
    const pdf = gerarPdf(pedido.corpo.colonia);
    return { status: 200, corpo: { pdf } };
  }
  // TODO: GET /jobs/<id>
  return { status: 404 };
}
"""

_M08C_202_SOLUCAO = r"""function tratar(pedido, ctx) {
  if (pedido.metodo === "POST" && pedido.caminho === "/relatorios/estoque") {
    const colonia = pedido.corpo && pedido.corpo.colonia;
    if (!colonia) {
      return { status: 400, cabecalhos: { "Content-Type": "application/problem+json" },
               corpo: { title: "Informe a colônia", status: 400 } };
    }
    const id = ctx.novoId("job");
    ctx.dados.jobs[id] = { status: "na_fila", colonia, criadoEm: ctx.agora() };
    ctx.dados.fila.push(id);
    return { status: 202, cabecalhos: { Location: `/jobs/${id}` }, corpo: { id, status: "na_fila" } };
  }
  const m = pedido.caminho.match(/^\/jobs\/([^/]+)$/);
  if (pedido.metodo === "GET" && m) {
    const job = ctx.dados.jobs[m[1]];
    if (!job) return { status: 404 };
    return { status: 200, corpo: { id: m[1], status: job.status } };
  }
  return { status: 404 };
}
"""

_D8W = {"jobs": {"j-881": {"status": "na_fila", "colonia": "leste"}, "j-882": {"status": "na_fila", "colonia": "sul"}}, "emails": []}

def _msg(mensagem, job):
    return _post("/interno/worker", {"mensagem": mensagem, "job": job})

_ACK = {"status": 200, "campos": {"ack": True}}

_M08C_WORKER_INICIAL = r"""function enviarEmail(ctx, colonia, job) {
  ctx.dados.emails.push({ para: colonia, job });
}

function tratar(pedido, ctx) {
  const { job: id } = pedido.corpo;
  const job = ctx.dados.jobs[id];
  job.pdf = `relatorio-${id}.pdf`; // os 4 minutos de trabalho
  enviarEmail(ctx, job.colonia, id);
  job.status = "concluido";
  return { status: 200, corpo: { ack: true } };
}
"""

_M08C_WORKER_SOLUCAO = r"""function enviarEmail(ctx, colonia, job) {
  ctx.dados.emails.push({ para: colonia, job });
}

function tratar(pedido, ctx) {
  const { job: id } = pedido.corpo;
  const job = ctx.dados.jobs[id];
  if (!job) {
    ctx.log("job desconhecido", id);
    return { status: 200, corpo: { ack: true, efeito: "nenhum" } }; // confirmar para não girar para sempre
  }
  if (job.status === "concluido") {
    return { status: 200, corpo: { ack: true, efeito: "já feito" } }; // repetição: confirma sem efeito
  }
  job.pdf = `relatorio-${id}.pdf`;
  enviarEmail(ctx, job.colonia, id);
  job.status = "concluido";
  return { status: 200, corpo: { ack: true, efeito: "enviado" } };
}
"""

def _falha(tentativa, status, retry_after=None):
    c = {"tentativa": tentativa, "status": status}
    if retry_after is not None: c["retryAfter"] = retry_after
    return _post("/interno/politica", c)

def _repetir(s):
    return {"status": 200, "campos": {"acao": "repetir", "atrasoS": s}}

_DLQ = {"status": 200, "campos": {"acao": "dead_letter"}}

_M08C_POLITICA_INICIAL = r"""function tratar(pedido, ctx) {
  const { tentativa, status, retryAfter } = pedido.corpo;
  // Hoje: repete tudo, na hora, para sempre.
  return { status: 200, corpo: { acao: "repetir", atrasoS: 0 } };
}
"""

_M08C_POLITICA_SOLUCAO = r"""const BASE_S = 2;
const TETO_S = 30;
const MAX_TENTATIVAS = 8; // contando a primeira
const TRANSITORIOS = new Set([0, 408, 429, 500, 502, 503, 504]); // 0 = timeout ou conexão caiu

function tratar(pedido, ctx) {
  const { tentativa, status, retryAfter } = pedido.corpo;
  if (!TRANSITORIOS.has(status)) {
    return { status: 200, corpo: { acao: "dead_letter", motivo: "erro permanente" } };
  }
  if (tentativa >= MAX_TENTATIVAS) {
    return { status: 200, corpo: { acao: "dead_letter", motivo: "tentativas esgotadas" } };
  }
  let atrasoS = Math.min(TETO_S, BASE_S * 2 ** (tentativa - 1));
  if (status === 429 && retryAfter) atrasoS = Math.max(atrasoS, retryAfter); // nunca antes do que o parceiro pediu
  return { status: 200, corpo: { acao: "repetir", atrasoS } };
}
"""

_D8T = {"jobs": {"job_6": {"status": "na_fila"}, "job_7": {"status": "processando"},
                 "job_8": {"status": "concluido", "resultado": "/relatorios/rel_8.pdf"},
                 "job_9": {"status": "falhou", "erro": "colônia sem estoque cadastrado"}}}

_M08C_TRANSF_INICIAL = r"""function tratar(pedido, ctx) {
  const id = pedido.caminho.split("/")[2];
  const job = ctx.dados.jobs[id];
  // TODO: 303 quando concluído, Retry-After enquanto anda, DELETE só antes de começar
  return { status: 200, corpo: { id, status: job.status } };
}
"""

_M08C_TRANSF_SOLUCAO = r"""const EM_ANDAMENTO = new Set(["na_fila", "processando"]);

function tratar(pedido, ctx) {
  const m = pedido.caminho.match(/^\/jobs\/([^/]+)$/);
  const job = m && ctx.dados.jobs[m[1]];
  if (!job) return { status: 404 };
  const id = m[1];

  if (pedido.metodo === "GET") {
    if (job.status === "concluido") return { status: 303, cabecalhos: { Location: job.resultado } };
    if (EM_ANDAMENTO.has(job.status)) {
      return { status: 200, cabecalhos: { "Retry-After": "5" }, corpo: { id, status: job.status } };
    }
    return { status: 200, corpo: { id, status: job.status, ...(job.erro ? { erro: job.erro } : {}) } };
  }

  if (pedido.metodo === "DELETE") {
    if (job.status !== "na_fila") {
      return { status: 409, cabecalhos: { "Content-Type": "application/problem+json" },
               corpo: { title: `O job está ${job.status} e não pode ser cancelado`, status: 409 } };
    }
    job.status = "cancelado"; // o worker confere o status antes de começar
    return { status: 200, corpo: { id, status: "cancelado" } };
  }
  return { status: 405, cabecalhos: { Allow: "GET, DELETE" } };
}
"""

M.append(missao("m08c", 8, L("O pull request do Tico", "Tico's pull request"), "tico",
  L("Sexta, 10:00. Depois do relatório triplicado e da fila que não esvaziava, o Tico reescreveu tudo num fim de semana e abriu o pull request #212. A Ada devolveu com três comentários: \"O POST ainda segura a conexão por 4 minutos. O worker manda outro e-mail se a mensagem voltar. E a política repete o 422 do cartão vencido, na hora, para sempre.\" O PR só entra quando os testes de comportamento passarem, e o Tico pediu ajuda.",
    "Friday, 10:00. After the triplicated report and the queue that wouldn't drain, Tico rewrote everything over a weekend and opened pull request #212. Ada sent it back with three comments: \"The POST still holds the connection for 4 minutes. The worker sends another email if the message comes back. And the policy retries the expired-card 422, immediately, forever.\" The PR only goes in once the behaviour tests pass, and Tico has asked for help."),
  L("A API que aceita trabalho demorado faz três coisas e para: **valida**, **grava** o job e o põe na fila, e responde **202** com `Location` apontando para o recurso de status. O worker recebe cada mensagem **pelo menos uma vez**, então a proteção contra repetição mora no **efeito**: antes de mandar o e-mail, ele confere se aquele job já foi feito, pela **chave de negócio** (o id do job), e não pelo id da mensagem, que muda quando alguém reenfileira. Repetição também precisa ser confirmada (ack), senão a mensagem volta de novo. A política de nova tentativa é uma **função pura**: dado o número da tentativa e o erro, decide entre repetir, com quanto de espera, e mandar para a dead letter. Pura quer dizer que dá para testar sem fila, sem relógio e sem rede; o jitter entra depois, sobre o valor que ela calcula.",
    "An API that accepts long-running work does three things and stops: it **validates**, **records** the job and queues it, and replies **202** with `Location` pointing to the status resource. The worker receives each message **at least once**, so protection against repeats lives in the **effect**: before sending the email, it checks whether that job is already done, by the **business key** (the job id), not by the message id, which changes when someone re-enqueues. A repeat must still be acknowledged, or the message comes back yet again. The retry policy is a **pure function**: given the attempt number and the error, it decides between retrying, with how long a wait, and sending to the dead letter queue. Pure means it can be tested with no queue, no clock and no network; jitter is applied afterwards, on top of the value it computes."),
  [termo(L("Recurso de status", "Status resource"), L("URL própria do job (`/jobs/job_1`), devolvida no `Location` do 202, que o cliente consulta até o fim.", "The job's own URL (`/jobs/job_1`), returned in the 202's `Location`, which the client polls until it's done.")),
   termo(L("Chave de negócio", "Business key"), L("O identificador do efeito (o job, o pedido), que não muda entre reentregas, ao contrário do id da mensagem.", "The identifier of the effect (the job, the order), which doesn't change between redeliveries, unlike the message id.")),
   termo(L("Teto do backoff", "Backoff cap"), L("Limite máximo da espera entre tentativas, para o backoff exponencial não chegar a horas.", "The maximum wait between attempts, so exponential backoff doesn't stretch to hours."))],
  [oficina(L("Escreva a entrada. `POST /relatorios/estoque` com `{\"colonia\": \"leste\"}` cria um id com `ctx.novoId(\"job\")`, grava `ctx.dados.jobs[id] = {status: \"na_fila\", colonia}`, põe o id em `ctx.dados.fila` e responde **202** com `Location: /jobs/<id>` e corpo `{id, status}`. Sem colônia (ou com JSON inválido): 400 e nada na fila. `GET /jobs/<id>` devolve 200 com `{id, status}`, ou 404 se o job não existe.",
            "Write the entry point. `POST /relatorios/estoque` with `{\"colonia\": \"leste\"}` creates an id with `ctx.novoId(\"job\")`, records `ctx.dados.jobs[id] = {status: \"na_fila\", colonia}`, pushes the id onto `ctx.dados.fila` and replies **202** with `Location: /jobs/<id>` and body `{id, status}`. With no colony (or invalid JSON): 400 and nothing queued. `GET /jobs/<id>` returns 200 with `{id, status}`, or 404 if the job doesn't exist."),
     _M08C_202_INICIAL,
     [{"nome": L("Pedido aceito: 202 com Location", "Request accepted: 202 with Location"), "dados": {"jobs": {}, "fila": []},
       "passos": [passo(_post("/relatorios/estoque", {"colonia": "leste"}), {"status": 202, "cabecalhos": {"Location": "/jobs/job_1"}, "campos": {"id": "job_1", "status": "na_fila"}})]},
      {"nome": L("O job fica gravado e na fila", "The job is recorded and queued"), "dados": {"jobs": {}, "fila": []},
       "passos": [passo(_post("/relatorios/estoque", {"colonia": "leste"}), {"status": 202, "dados": {"jobs.job_1.status": "na_fila", "jobs.job_1.colonia": "leste", "fila": ["job_1"]}})]},
      {"nome": L("O status pode ser consultado; job inexistente é 404", "The status can be polled; a missing job is 404"), "dados": {"jobs": {}, "fila": []},
       "passos": [passo(_post("/relatorios/estoque", {"colonia": "leste"}), {"status": 202}),
                  passo(_get("/jobs/job_1"), {"status": 200, "campos": {"id": "job_1", "status": "na_fila"}}),
                  passo(_get("/jobs/job_9"), {"status": 404})]},
      {"nome": L("Sem colônia ou JSON quebrado: 400 e nada na fila", "No colony or broken JSON: 400 and nothing queued"), "dados": {"jobs": {}, "fila": []},
       "passos": [passo(_post("/relatorios/estoque", {}), {"status": 400, "dados": {"fila": []}}),
                  passo(_post("/relatorios/estoque", "{\"colonia\": "), {"status": 400, "dados": {"fila": [], "jobs": {}}})]}],
     _M08C_202_SOLUCAO,
     L("O POST agora leva milissegundos: valida, grava, enfileira e devolve **202** com `Location`. O cliente não espera o PDF; consulta `/jobs/job_1` no ritmo que quiser, e o gateway nunca mais corta em 30 s. Validar **antes** de gravar evita que um corpo quebrado vire um job que só vai falhar no worker, 4 minutos e três tentativas depois. Note que `pedido.corpo` é `undefined` quando o JSON é inválido: `pedido.corpo.colonia` quebraria com 500.",
       "The POST now takes milliseconds: it validates, records, queues and returns **202** with `Location`. The client doesn't wait for the PDF; it polls `/jobs/job_1` at whatever pace it likes, and the gateway never cuts it off at 30 s again. Validating **before** recording stops a broken body from becoming a job that only fails in the worker, 4 minutes and three attempts later. Note that `pedido.corpo` is `undefined` when the JSON is invalid: `pedido.corpo.colonia` would crash with a 500."),
     [L("O que o POST precisa devolver para o cliente saber onde acompanhar o job?", "What must the POST return so the client knows where to follow the job?"),
      L("`const id = ctx.novoId(\"job\")`, depois `return { status: 202, cabecalhos: { Location: \"/jobs/\" + id }, corpo: { id, status: \"na_fila\" } }`.", "`const id = ctx.novoId(\"job\")`, then `return { status: 202, cabecalhos: { Location: \"/jobs/\" + id }, corpo: { id, status: \"na_fila\" } }`.")],
     contexto=troca(L("O que a colônia Leste deve receber", "What the Leste colony should get"),
       "POST /relatorios/estoque\n{\"colonia\":\"leste\"}\n\nHTTP/1.1 202 Accepted\nLocation: /jobs/job_1\n\n{\"id\":\"job_1\",\"status\":\"na_fila\"}")),
   oficina(L("Agora o worker. A fila chama `POST /interno/worker` com `{mensagem, job}`. Gere o PDF, mande o e-mail com `enviarEmail` e marque o job como `concluido`. A fila entrega **pelo menos uma vez**, e às vezes alguém reenfileira o mesmo job com outro id de mensagem: o e-mail não pode sair duas vezes. Responda sempre 200 com `{ack: true}`, inclusive na repetição, para a mensagem sair da fila.",
            "Now the worker. The queue calls `POST /interno/worker` with `{mensagem, job}`. Generate the PDF, send the email with `enviarEmail` and mark the job `concluido`. The queue delivers **at least once**, and sometimes someone re-enqueues the same job under another message id: the email must not go out twice. Always reply 200 with `{ack: true}`, including on a repeat, so the message leaves the queue."),
     _M08C_WORKER_INICIAL,
     [{"nome": L("Primeira entrega: processa e confirma", "First delivery: processes and acknowledges"), "dados": _D8W,
       "passos": [passo(_msg("msg_1", "j-881"), {**_ACK, "dados": {"emails.length": 1, "jobs.j-881.status": "concluido"}})]},
      {"nome": L("A visibilidade venceu e a mensagem voltou duas vezes: um e-mail só", "Visibility expired and the message came back twice: one email only"), "dados": _D8W,
       "passos": [passo(_msg("msg_1", "j-881"), _ACK), passo(_msg("msg_1", "j-881"), _ACK), passo(_msg("msg_1", "j-881"), {**_ACK, "dados": {"emails.length": 1}})]},
      {"nome": L("Mesmo job reenfileirado com outro id de mensagem: um e-mail só", "Same job re-enqueued under another message id: one email only"), "dados": _D8W,
       "passos": [passo(_msg("msg_1", "j-881"), _ACK), passo(_msg("msg_7", "j-881"), {**_ACK, "dados": {"emails.length": 1}})]},
      {"nome": L("Dois jobs diferentes: dois e-mails", "Two different jobs: two emails"), "dados": _D8W,
       "passos": [passo(_msg("msg_1", "j-881"), _ACK), passo(_msg("msg_2", "j-882"), {**_ACK, "dados": {"emails.length": 2, "emails.1.para": "sul"}})]}],
     _M08C_WORKER_SOLUCAO,
     L("A pergunta certa é \"este **job** já foi feito?\", e não \"esta **mensagem** já chegou?\". O id da mensagem protege da reentrega pela visibilidade, mas não do job reenfileirado à mão ou publicado duas vezes pelo produtor. Na repetição, o worker confirma com `ack` sem efeito; se respondesse erro, a mensagem voltaria de novo e de novo. Aqui tudo roda num passo só; na vida real, marcar o job e registrar o envio têm de ir juntos (na mesma transação, ou com uma chave de idempotência no provedor de e-mail), senão uma queda entre os dois manda o e-mail de novo.",
       "The right question is \"has this **job** been done?\", not \"has this **message** arrived?\". The message id protects against redelivery via visibility, but not against a job re-enqueued by hand or published twice by the producer. On a repeat, the worker acknowledges with `ack` and no effect; if it replied with an error, the message would come back again and again. Here it all runs in a single step; in real life, marking the job and recording the send must go together (in the same transaction, or with an idempotency key at the email provider), or a crash between the two sends the email again."),
     [L("Qual informação é igual em todas as entregas do mesmo trabalho, mesmo com id de mensagem diferente?", "Which piece of information is the same in every delivery of the same work, even with a different message id?"),
      L("`if (job.status === \"concluido\") return { status: 200, corpo: { ack: true } };` antes de mandar o e-mail.", "`if (job.status === \"concluido\") return { status: 200, corpo: { ack: true } };` before sending the email.")]),
   numero(L("A política nova da Ada: base 2 s, dobrando a cada falha, **teto de 30 s**, no máximo **8 tentativas** contando a primeira, sem jitter. Para uma mensagem que falha com 503 em todas, quantos segundos de espera se passam entre a primeira tentativa e a ida para a dead letter?",
            "Ada's new policy: base 2 s, doubling on each failure, **30 s cap**, at most **8 attempts** counting the first, no jitter. For a message that fails with a 503 every time, how many seconds of waiting pass between the first attempt and it going to the dead letter queue?"),
     120, L("Há espera depois das falhas 1 a 7 (depois da 8ª, vai para a dead letter): 2, 4, 8, 16, e então 32 e 64 batem no teto e viram 30, 30, 30. Soma: 2 + 4 + 8 + 16 + 30 + 30 + 30 = **120 s**. Sem o teto seriam 254 s, e com 12 tentativas, mais de 2 horas.",
       "There's a wait after failures 1 to 7 (after the 8th, it goes to the dead letter queue): 2, 4, 8, 16, then 32 and 64 hit the cap and become 30, 30, 30. Sum: 2 + 4 + 8 + 16 + 30 + 30 + 30 = **120 s**. Without the cap it would be 254 s, and with 12 attempts, over 2 hours."),
     [L("Com 8 tentativas, quantas esperas existem entre elas?", "With 8 attempts, how many waits are there between them?"),
      L("Sete esperas: 2, 4, 8, 16, e as três seguintes já passam de 30.", "Seven waits: 2, 4, 8, 16, and the next three already exceed 30.")], unidade="s", tolerancia=0.01,
     dica_erro=L("Confira o teto: nenhuma espera passa de 30 s, e são 7 esperas, não 8.", "Check the cap: no wait exceeds 30 s, and there are 7 waits, not 8.")),
   oficina(L("Escreva essa política. O worker chama `POST /interno/politica` com `{tentativa, status, retryAfter?}`: `tentativa` é o número da tentativa que acabou de falhar (1 = a primeira), `status` é o que a Estação Sul devolveu (0 = timeout ou conexão caiu). Responda 200 com `{acao: \"repetir\", atrasoS}` ou `{acao: \"dead_letter\"}`. Transitórios: 0, 408, 429, 500, 502, 503, 504; qualquer outro é permanente e vai **direto** para a dead letter. Atraso: `min(30, 2 × 2^(tentativa − 1))`; na 8ª falha, dead letter. Num 429, nunca espere menos que o `retryAfter`.",
            "Write that policy. The worker calls `POST /interno/politica` with `{tentativa, status, retryAfter?}`: `tentativa` is the number of the attempt that just failed (1 = the first), `status` is what Estação Sul returned (0 = timeout or dropped connection). Reply 200 with `{acao: \"repetir\", atrasoS}` or `{acao: \"dead_letter\"}`. Transient: 0, 408, 429, 500, 502, 503, 504; anything else is permanent and goes **straight** to the dead letter queue. Delay: `min(30, 2 × 2^(tentativa − 1))`; on the 8th failure, dead letter. On a 429, never wait less than `retryAfter`."),
     _M08C_POLITICA_INICIAL,
     [{"nome": L("Erro transitório: a espera dobra a cada falha", "Transient error: the wait doubles with each failure"),
       "passos": [passo(_falha(1, 503), _repetir(2)), passo(_falha(2, 0), _repetir(4)), passo(_falha(3, 504), _repetir(8))]},
      {"nome": L("O teto segura a espera em 30 s", "The cap holds the wait at 30 s"),
       "passos": [passo(_falha(5, 502), _repetir(30)), passo(_falha(7, 500), _repetir(30))]},
      {"nome": L("Erro permanente não se repete (o cartão vencido do #77120)", "A permanent error isn't retried (#77120's expired card)"),
       "passos": [passo(_falha(1, 422), _DLQ), passo(_falha(1, 400), _DLQ), passo(_falha(2, 404), _DLQ)]},
      {"nome": L("Depois da 8ª falha, dead letter", "After the 8th failure, dead letter"),
       "passos": [passo(_falha(7, 503), _repetir(30)), passo(_falha(8, 503), _DLQ)]},
      {"nome": L("429 respeita o Retry-After do parceiro", "429 honours the partner's Retry-After"),
       "passos": [passo(_falha(1, 429, 20), _repetir(20)), passo(_falha(6, 429, 5), _repetir(30))]}],
     _M08C_POLITICA_SOLUCAO,
     L("Primeiro a natureza do erro: 422 não melhora com o tempo, então vai direto para a dead letter, e o #77120 para de ser tentado 1.900 vezes. Depois o limite de tentativas, e só então a espera: `min(30, 2 × 2^(n−1))`. No 429, o `max` entre o backoff e o `Retry-After` respeita o parceiro sem encurtar o seu próprio intervalo. Por ser uma função pura, ela se testa em milissegundos; em produção, o jitter total sorteia entre 0 e esse valor para os 10.000 jobs não voltarem juntos.",
       "First the nature of the error: a 422 won't improve with time, so it goes straight to the dead letter queue, and #77120 stops being tried 1,900 times. Then the attempt limit, and only then the wait: `min(30, 2 × 2^(n−1))`. On a 429, the `max` of the backoff and `Retry-After` respects the partner without shortening your own interval. Being a pure function, it tests in milliseconds; in production, full jitter draws between 0 and that value so the 10,000 jobs don't come back together."),
     [L("Em que ordem você decide: tipo de erro, número de tentativas ou tamanho da espera?", "In what order do you decide: error type, attempt count or wait length?"),
      L("`if (!TRANSITORIOS.has(status)) return dead_letter; if (tentativa >= 8) return dead_letter; let atrasoS = Math.min(30, 2 * 2 ** (tentativa - 1));`", "`if (!TRANSITORIOS.has(status)) return dead_letter; if (tentativa >= 8) return dead_letter; let atrasoS = Math.min(30, 2 * 2 ** (tentativa - 1));`")])],
  oficina(L("Caso novo: a colônia Leste quer acompanhar e cancelar. `GET /jobs/<id>`: `na_fila` ou `processando` → 200 com `{id, status}` e `Retry-After: 5`; `concluido` → **303 See Other** com `Location` igual a `job.resultado`; `falhou` → 200 com `{id, status, erro}` e sem `Retry-After`. `DELETE /jobs/<id>`: só cancela o que está `na_fila` (vira `cancelado`, 200); o que já começou ou terminou leva 409. Job inexistente: 404.",
          "New case: the Leste colony wants to follow and cancel. `GET /jobs/<id>`: `na_fila` or `processando` → 200 with `{id, status}` and `Retry-After: 5`; `concluido` → **303 See Other** with `Location` set to `job.resultado`; `falhou` → 200 with `{id, status, erro}` and no `Retry-After`. `DELETE /jobs/<id>`: only cancels what is `na_fila` (it becomes `cancelado`, 200); anything already started or finished gets 409. A missing job: 404."),
    _M08C_TRANSF_INICIAL,
    [{"nome": L("Em andamento: 200 com Retry-After", "In progress: 200 with Retry-After"), "dados": _D8T,
      "passos": [passo(_get("/jobs/job_7"), {"status": 200, "cabecalhos": {"Retry-After": "5"}, "campos": {"status": "processando"}}),
                 passo(_get("/jobs/job_6"), {"status": 200, "cabecalhos": {"Retry-After": "5"}, "campos": {"status": "na_fila"}})]},
     {"nome": L("Concluído: 303 para o resultado", "Done: 303 to the result"), "dados": _D8T,
      "passos": [passo(_get("/jobs/job_8"), {"status": 303, "cabecalhos": {"Location": "/relatorios/rel_8.pdf", "Retry-After": False}})]},
     {"nome": L("Falhou: diz o porquê e não manda voltar", "Failed: says why and doesn't ask the client back"), "dados": _D8T,
      "passos": [passo(_get("/jobs/job_9"), {"status": 200, "cabecalhos": {"Retry-After": False}, "campos": {"status": "falhou", "erro": "colônia sem estoque cadastrado"}})]},
     {"nome": L("Cancelar só o que não começou", "Cancel only what hasn't started"), "dados": _D8T,
      "passos": [passo({"metodo": "DELETE", "rota": "/jobs/job_7"}, {"status": 409, "dados": {"jobs.job_7.status": "processando"}}),
                 passo({"metodo": "DELETE", "rota": "/jobs/job_6"}, {"status": 200, "campos": {"status": "cancelado"}}),
                 passo(_get("/jobs/job_6"), {"status": 200, "cabecalhos": {"Retry-After": False}, "campos": {"status": "cancelado"}})]},
     {"nome": L("Job que não existe: 404, sem quebrar", "A job that doesn't exist: 404, without crashing"), "dados": _D8T,
      "passos": [passo(_get("/jobs/job_99"), {"status": 404}), passo({"metodo": "DELETE", "rota": "/jobs/job_99"}, {"status": 404})]}],
    _M08C_TRANSF_SOLUCAO,
    L("O recurso de status é o contrato do assíncrono. Enquanto anda, 200 com `Retry-After` diz ao cliente quando perguntar de novo, em vez de martelar a API. Concluído, **303 See Other** manda o cliente buscar o resultado com GET em outra URL. Estados finais (`falhou`, `cancelado`) não levam `Retry-After`, porque não há o que esperar. Cancelar um job que já está processando pediria parar um worker no meio, então a resposta honesta é 409; o cancelado continua visível, e o worker confere o status antes de começar.",
      "The status resource is the asynchronous contract. While it runs, 200 with `Retry-After` tells the client when to ask again, instead of hammering the API. Once done, **303 See Other** sends the client to fetch the result with a GET at another URL. Final states (`falhou`, `cancelado`) carry no `Retry-After`, since there's nothing to wait for. Cancelling a job that's already processing would mean stopping a worker midway, so the honest answer is 409; the cancelled job stays visible, and the worker checks the status before starting."),
    [L("Quais estados ainda vão mudar, e quais são finais?", "Which states will still change, and which are final?"),
     L("`concluido` → `{ status: 303, cabecalhos: { Location: job.resultado } }`; `Retry-After` só para `na_fila` e `processando`.", "`concluido` → `{ status: 303, cabecalhos: { Location: job.resultado } }`; `Retry-After` only for `na_fila` and `processando`.")]),
  L("Aceite com **202 e Location**, proteja o **efeito** pela chave de negócio e decida a nova tentativa numa função pura: permanente vai direto para a dead letter.", "Accept with **202 and Location**, protect the **effect** by its business key and decide retries in a pure function: permanent errors go straight to the dead letter queue."),
  [escolha(L("A mesma mensagem do job j-881 chega pela segunda vez, e o job já está `concluido`. O que o worker faz?", "The same message for job j-881 arrives a second time, and the job is already `concluido`. What does the worker do?"),
     [(L("Responde erro, para a fila saber que é repetida", "Replies with an error, so the queue knows it's a repeat"), False, L("Erro faz a mensagem voltar, e ela gira até a dead letter.", "An error makes the message return, and it cycles until the dead letter queue.")),
      (L("Processa de novo; e-mail duplicado é inofensivo", "Processes it again; a duplicate email is harmless"), False, L("Foi exatamente o incidente da colônia Leste.", "That was exactly the Leste colony's incident.")),
      (L("Confirma (ack) sem refazer o efeito", "Acknowledges (ack) without redoing the effect"), True, L("Isso: a mensagem sai da fila e nada se repete.", "Right: the message leaves the queue and nothing repeats."))],
     L("Repetição: ack sem efeito.", "Repeat: ack with no effect."),
     [L("O que acontece com uma mensagem que não recebe ack?", "What happens to a message that gets no ack?"), L("O efeito já aconteceu?", "Has the effect already happened?")]),
   escolha(L("A Estação Sul devolve 422 (cartão vencido) na primeira tentativa. O que a política faz?", "Estação Sul returns 422 (expired card) on the first attempt. What does the policy do?"),
     [(L("Manda direto para a dead letter", "Sends it straight to the dead letter queue"), True, L("Isso: erro permanente não melhora com espera.", "Right: a permanent error doesn't improve with waiting.")),
      (L("Repete com backoff até a 8ª tentativa", "Retries with backoff until the 8th attempt"), False, L("Gasta 7 tentativas num resultado que nunca muda.", "It wastes 7 attempts on a result that never changes.")),
      (L("Repete uma vez, para garantir", "Retries once, just in case"), False, L("O cartão continua vencido um segundo depois.", "The card is still expired a second later."))],
     L("422 é permanente: dead letter na hora.", "422 is permanent: dead letter right away."),
     [L("Esperar muda um cartão vencido?", "Does waiting change an expired card?"), L("Transitório ou permanente?", "Transient or permanent?")])],
  resumo=L("O PR do Tico precisa aceitar com 202, não repetir o e-mail e parar de repetir erro permanente, e os testes conferem pelo comportamento.", "Tico's PR must accept with a 202, not repeat the email and stop retrying permanent errors, and the tests check the behaviour."),
  oficina=True))

# ======================= Mundo 9 · Events =======================
M.append(missao("m09a", 9, L("A assinatura que não confere", "The signature that doesn't match"), "tico",
  L("A colônia Ribeira manda webhooks `pagamento.confirmado` para `POST /webhooks/ribeira`, com o cabeçalho `Ribeira-Assinatura: t=1797850800,v1=5f2c…`: um HMAC-SHA256 de `t.corpo` com o segredo que só a Atlas e a Ribeira conhecem. Desde segunda, 18% dos webhooks levam 401. O Tico escreveu o receptor e jura que a conta está certa. E a auditoria achou outra coisa: um evento de três dias atrás foi reenviado por alguém de fora e creditou 40 sementes de novo.",
    "The Ribeira colony sends `pagamento.confirmado` webhooks to `POST /webhooks/ribeira`, with the header `Ribeira-Assinatura: t=1797850800,v1=5f2c…`: an HMAC-SHA256 of `t.body` using a secret only Atlas and Ribeira know. Since Monday, 18% of the webhooks get a 401. Tico wrote the receiver and swears the maths is right. And the audit found something else: an event from three days ago was resent by an outsider and credited 40 seeds again."),
  L("Webhook assinado (estilo Stripe e GitHub): o emissor calcula **HMAC-SHA256** com um segredo compartilhado sobre os **bytes crus** do corpo, e o receptor refaz a conta sobre os mesmos bytes, **antes** de interpretar o JSON. Re-serializar o JSON muda espaços, ordem e escapes, e a assinatura deixa de bater. Incluir um **timestamp** na conta assinada e recusar o que estiver fora da tolerância (5 minutos é o padrão da Stripe) barra a **repetição** de um pedido capturado. A comparação tem que ser em **tempo constante** (`hmac.compare_digest`), para não revelar quantos caracteres acertou. Cada parceiro tem o **seu** segredo, e a troca de segredo aceita o antigo e o novo por um período.",
    "Signed webhooks (Stripe and GitHub style): the sender computes an **HMAC-SHA256** with a shared secret over the body's **raw bytes**, and the receiver redoes the calculation over the same bytes, **before** parsing the JSON. Re-serialising the JSON changes whitespace, order and escapes, and the signature stops matching. Including a **timestamp** in the signed content and rejecting anything outside the tolerance (5 minutes is Stripe's default) blocks **replay** of a captured request. The comparison must be **constant-time** (`hmac.compare_digest`), so it doesn't reveal how many characters matched. Each partner has **its own** secret, and secret rotation accepts both old and new for a period."),
  [termo(L("HMAC", "HMAC"), L("Código de autenticação feito com um segredo compartilhado: prova quem enviou e que o corpo não mudou.", "An authentication code made with a shared secret: proves who sent it and that the body hasn't changed.")),
   termo(L("Replay", "Replay"), L("Reenviar um pedido legítimo capturado, com a assinatura original, para repetir o efeito.", "Resending a captured legitimate request, with its original signature, to repeat the effect.")),
   termo(L("Comparação em tempo constante", "Constant-time comparison"), L("Comparar sempre todos os bytes, levando o mesmo tempo, acerte ou erre.", "Always comparing every byte, taking the same time, match or not."))],
  [escolha(L("Este é o código do Tico e um dos pedidos que falharam. Por que 18% dão 401?", "This is Tico's code and one of the failing requests. Why do 18% get a 401?"),
     [(L("O segredo da Ribeira expirou na segunda e só parte dos servidores dela foi atualizada", "Ribeira's secret expired on Monday and only some of its servers were updated"), False,
       L("Então falhariam pedidos de servidores específicos, sem relação com o conteúdo. Aqui falham os que têm acento ou decimal.", "Then requests from specific servers would fail, unrelated to content. Here the ones with accents or decimals fail.")),
      (L("O HMAC é calculado sobre o JSON re-serializado, que tem bytes diferentes do corpo assinado", "The HMAC is computed over the re-serialised JSON, whose bytes differ from the signed body"), True,
       L("Isso: `json.dumps` troca \"ç\" por \\u00e7, tira o zero de 10.50 e muda espaços. Bytes diferentes, HMAC diferente.", "Right: `json.dumps` turns \"ç\" into \\u00e7, drops the zero from 10.50 and changes spacing. Different bytes, different HMAC.")),
      (L("Falta converter a assinatura recebida de hexadecimal para base64 antes de comparar", "The received signature must be converted from hex to base64 before comparing"), False,
       L("Se o formato estivesse errado, falhariam 100%, não 18%.", "If the format were wrong, 100% would fail, not 18%."))],
     L("A assinatura vale para **bytes**, não para \"o mesmo JSON\". Leia o corpo cru, confira a assinatura sobre ele e só depois faça `json.loads`. Os 18% são os eventos com acento, decimais como 10.50 ou espaçamento diferente.", "The signature covers **bytes**, not \"the same JSON\". Read the raw body, check the signature over it and only then call `json.loads`. The 18% are the events with accents, decimals like 10.50 or different spacing."),
     [L("O que os pedidos que falham têm em comum?", "What do the failing requests have in common?"), L("`json.dumps(json.loads(x))` devolve os mesmos bytes que x?", "Does `json.dumps(json.loads(x))` give back the same bytes as x?")],
     contexto=troca(L("Receptor do Tico", "Tico's receiver"), "dados = json.loads(request.body)\nconta = f\"{t}.{json.dumps(dados)}\"\nesperada = hmac.new(segredo, conta.encode(), sha256).hexdigest()\n\n# pedido que falhou:\n{\"evento\":\"pagamento.confirmado\",\"colonia\":\"Formosa do Ribeirão\",\"valor\":10.50}\n# o que json.dumps produziu:\n{\"evento\": \"pagamento.confirmado\", \"colonia\": \"Formosa do Ribeir\\u00e3o\", \"valor\": 10.5}")),
   multipla(L("Quais práticas o receptor da Ribeira deve seguir?", "Which practices should the Ribeira receiver follow?"),
     [(L("Calcular o HMAC sobre os bytes crus do corpo, antes de interpretar o JSON", "Compute the HMAC over the body's raw bytes, before parsing the JSON"), True),
      (L("Assinar `t.corpo`, para que o timestamp também seja protegido", "Sign `t.body`, so the timestamp is protected too"), True),
      (L("Recusar quando a diferença entre agora e `t` passar de 5 minutos", "Reject when the gap between now and `t` exceeds 5 minutes"), True),
      (L("Usar um único segredo para todos os parceiros, mais fácil de guardar", "Use a single secret for every partner, easier to store"), False),
      (L("Registrar no log a assinatura esperada quando falhar, para depurar", "Log the expected signature on failure, to debug"), False),
      (L("Comparar as assinaturas com `==`, que já é rápido e exato", "Compare signatures with `==`, which is already fast and exact"), False)],
     L("Corpo cru, timestamp dentro da conta, tolerância e comparação em tempo constante. Segredo único para todos significa que um parceiro pode forjar eventos de outro. E logar a assinatura esperada entrega a um atacante exatamente o valor que ele precisa para aquele corpo.", "Raw body, timestamp inside the signed content, a tolerance and constant-time comparison. One secret for everyone means one partner can forge another's events. And logging the expected signature hands an attacker exactly the value they need for that body."),
     [L("Pense em quem ganha com cada prática: você ou um atacante?", "Think about who benefits from each practice: you or an attacker?"), L("Três são defesas; três abrem brechas.", "Three are defences; three open holes.")]),
   escolha(L("O evento de três dias atrás que creditou 40 sementes de novo trazia a assinatura original, válida. A Ribeira também reentrega eventos que falharam, às vezes horas depois. A tolerância de 5 minutos vai recusar essas reentregas legítimas?", "The three-day-old event that credited 40 seeds again carried its original, valid signature. Ribeira also redelivers failed events, sometimes hours later. Will the 5-minute tolerance reject those legitimate redeliveries?"),
     [(L("Sim; por isso a tolerância precisa ser de 3 dias, o mesmo prazo das reentregas", "Yes; that's why the tolerance must be 3 days, matching the redelivery window"), False,
       L("Com 3 dias, o replay da auditoria passaria de novo.", "With 3 days, the audit's replay would get through again.")),
      (L("Sim, e a Atlas deve pedir à Ribeira para nunca reentregar", "Yes, and Atlas should ask Ribeira never to redeliver"), False,
       L("Sem reentrega, uma queda de 2 minutos na Atlas perderia pagamentos.", "Without redelivery, a 2-minute Atlas outage would lose payments.")),
      (L("Não: cada reentrega vem assinada com `t` novo, e quem replica não tem o segredo", "No: each redelivery is re-signed with a new `t`; a replayer lacks the secret"), True,
       L("Isso: é assim que a Stripe faz. O `t` de uma reentrega é o momento do envio, não da criação do evento.", "Right: that's how Stripe does it. A redelivery's `t` is the send time, not the event's creation time."))],
     L("O timestamp marca **o envio**. O emissor legítimo assina cada tentativa na hora; o atacante só tem a cópia antiga, com `t` antigo, e não consegue trocar `t` sem invalidar o HMAC. Por isso 5 minutos bastam.", "The timestamp marks **the send**. The legitimate sender signs each attempt there and then; the attacker only has the old copy, with the old `t`, and can't change `t` without breaking the HMAC. That's why 5 minutes is enough."),
     [L("Quem consegue gerar uma assinatura nova com `t` atual?", "Who can produce a fresh signature with a current `t`?"), L("Só quem tem o segredo.", "Only whoever holds the secret.")]),
   numero(L("A tolerância é de 300 s, e a entrega mais lenta da Ribeira leva 20 s da assinatura até chegar à Atlas. Qual é o maior atraso do relógio da Atlas em relação ao da Ribeira, em segundos, que ainda deixa passar todas as entregas?", "The tolerance is 300 s, and Ribeira's slowest delivery takes 20 s from signing to reaching Atlas. What is the largest amount, in seconds, that Atlas's clock can run ahead of Ribeira's and still accept every delivery?"),
     280, L("O receptor vê agora − t = trânsito + diferença de relógio. Para ficar em até 300 s com trânsito de 20 s, a diferença pode ser de no máximo **280 s**. Na prática, servidores sincronizados por NTP ficam a milissegundos; quando a tolerância começa a recusar pedidos legítimos, olhe o relógio antes de aumentar a janela.", "The receiver sees now − t = transit + clock difference. To stay within 300 s with 20 s of transit, the difference can be at most **280 s**. In practice, NTP-synced servers are milliseconds apart; when the tolerance starts rejecting legitimate requests, check the clock before widening the window."),
     [L("A diferença que o receptor mede soma o trânsito e o desvio do relógio.", "The gap the receiver measures adds transit and clock drift."), L("300 menos 20.", "300 minus 20.")], unidade="s", tolerancia=0.01,
     dica_erro=L("O trânsito consome parte da tolerância: subtraia.", "Transit uses up part of the tolerance: subtract.")),
   escolha(L("O Tico compara com `if recebida == esperada`. A Dona Ruth manda trocar por `hmac.compare_digest`. Por quê?", "Tico compares with `if recebida == esperada`. Dona Ruth orders a switch to `hmac.compare_digest`. Why?"),
     [(L("`==` para no primeiro caractere diferente, e o tempo revela quanto acertou", "`==` stops at the first mismatch, so the timing reveals how much matched"), True,
       L("Isso: medindo milhões de tentativas, dá para descobrir a assinatura caractere a caractere.", "Right: by timing millions of attempts, the signature can be discovered character by character.")),
      (L("`==` é lento demais para webhooks com muito volume", "`==` is too slow for high-volume webhooks"), False,
       L("`==` é até mais rápido; o problema é ser rápido de um jeito que vaza informação.", "`==` is actually faster; the problem is being fast in a way that leaks information.")),
      (L("`==` diferencia maiúsculas, e o hexadecimal da Ribeira pode vir em caixa alta", "`==` is case-sensitive, and the hex from Ribeira may arrive in upper case"), False,
       L("Normalizar a caixa é um detalhe; não é o risco de segurança que a Dona Ruth aponta.", "Normalising case is a detail; it isn't the security risk Dona Ruth is pointing at."))],
     L("A comparação comum sai cedo. A de **tempo constante** percorre todos os bytes sempre, então o tempo não diz nada sobre o quanto o palpite chegou perto.", "Ordinary comparison exits early. **Constant-time** comparison always walks every byte, so the timing says nothing about how close the guess was."),
     [L("Quanto tempo `==` leva quando o primeiro caractere já é diferente?", "How long does `==` take when the first character already differs?"), L("O tempo depende de quantos caracteres batem.", "The time depends on how many characters match.")]),
   multipla(L("A Atlas agora também **emite** webhooks: cada colônia cadastra uma URL e recebe `pedido.atualizado`. Quais práticas o emissor deve seguir?", "Atlas now also **sends** webhooks: each colony registers a URL and receives `pedido.atualizado`. Which practices should the sender follow?"),
     [(L("Assinar de novo cada tentativa, com `t` do momento do envio", "Re-sign every attempt, with `t` set to the send time"), True),
      (L("Reentregar com backoff por dias e, depois de muitas falhas seguidas, desativar o endpoint e avisar a colônia", "Redeliver with backoff for days and, after many consecutive failures, disable the endpoint and tell the colony"), True),
      (L("Na troca de segredo, mandar uma assinatura por segredo ativo durante a transição", "During secret rotation, send one signature per active secret during the transition"), True),
      (L("Guardar a assinatura da primeira tentativa e reutilizá-la nas reentregas, para economizar CPU", "Keep the first attempt's signature and reuse it on redeliveries, to save CPU"), False),
      (L("Mandar o segredo num cabeçalho, para a colônia conferir que ele bate com o cadastrado", "Send the secret in a header, so the colony can check it matches the registered one"), False)],
     L("O emissor espelha o que o receptor confere: assinatura nova a cada tentativa (senão a reentrega cai na tolerância de 5 minutos), reentrega com backoff, desativação com aviso quando o endpoint morre, e rotação sem quebra. A Stripe manda um `v1` por segredo ativo, por até 7 dias depois da troca. O padrão aberto **Standard Webhooks** formaliza isso com os cabeçalhos `webhook-id`, `webhook-timestamp` e `webhook-signature`. O segredo nunca viaja: só a assinatura feita com ele.", "The sender mirrors what the receiver checks: a fresh signature on every attempt (otherwise the redelivery falls foul of the 5-minute tolerance), redelivery with backoff, disabling with a notice when the endpoint dies, and rotation without breakage. Stripe sends one `v1` per active secret, for up to 7 days after a rotation. The open **Standard Webhooks** spec formalises this with the `webhook-id`, `webhook-timestamp` and `webhook-signature` headers. The secret never travels: only the signature made with it."),
     [L("Pense no receptor que você acabou de configurar: o que ele confere em cada entrega?", "Think about the receiver you just configured: what does it check on each delivery?"), L("Três práticas protegem a entrega; duas quebram a tolerância ou entregam o segredo.", "Three practices protect delivery; two break the tolerance or give away the secret.")]),
   escolha(L("No painel de webhooks da Atlas, uma colônia cadastra `http://10.0.0.5/admin` como URL de entrega. Outra cadastra `https://hook.exemplo.col`, que resolve para `169.254.169.254`. O que o emissor faz?", "In Atlas's webhook dashboard, a colony registers `http://10.0.0.5/admin` as its delivery URL. Another registers `https://hook.exemplo.col`, which resolves to `169.254.169.254`. What does the sender do?"),
     [(L("Aceitar as duas: a URL é responsabilidade de quem cadastrou, e o corpo vai assinado", "Accept both: the URL is the registrant's responsibility, and the body is signed"), False,
       L("A assinatura protege quem recebe, não a rede da Atlas. O pedido sai de dentro da sua infraestrutura e alcança o painel interno e o serviço de metadados da nuvem, que entrega credenciais.", "The signature protects the receiver, not Atlas's network. The request leaves from inside your infrastructure and reaches the internal admin panel and the cloud metadata service, which hands out credentials.")),
      (L("Resolver o DNS, recusar IP privado, loopback e link-local, exigir HTTPS e não seguir redirect", "Resolve DNS, refuse private, loopback and link-local IPs, require HTTPS and don't follow redirects"), True,
       L("Isso: é a defesa contra SSRF (OWASP API7:2023). A checagem vale para o IP resolvido na hora de cada envio, porque o DNS pode mudar depois do cadastro.", "Right: it's the defence against SSRF (OWASP API7:2023). The check applies to the IP resolved at each send, because DNS can change after registration.")),
      (L("Recusar só a primeira, porque o texto da URL mostra um IP privado; a outra tem um nome de domínio", "Refuse only the first, because the URL text shows a private IP; the other has a domain name"), False,
       L("Filtrar o texto da URL não basta: um domínio qualquer pode resolver para um IP interno, e um redirect pode levar até ele.", "Filtering the URL text isn't enough: any domain can resolve to an internal IP, and a redirect can lead there.")),
     ],
     L("Quem emite webhooks faz pedidos para URLs escolhidas por terceiros, de dentro da própria rede: é o cenário clássico de **SSRF** (OWASP API7:2023). `169.254.169.254` é o serviço de metadados das nuvens; `10.x`, `172.16–31.x` e `192.168.x` são privados. Resolva o nome, recuse esses intervalos (e `127.0.0.0/8`, `::1`), exija HTTPS, não siga redirecionamentos e, se puder, envie por um proxy de saída isolado.", "Whoever sends webhooks makes requests to third-party-chosen URLs from inside their own network: the classic **SSRF** scenario (OWASP API7:2023). `169.254.169.254` is the cloud metadata service; `10.x`, `172.16–31.x` and `192.168.x` are private. Resolve the name, refuse those ranges (and `127.0.0.0/8`, `::1`), require HTTPS, don't follow redirects and, if you can, send through an isolated egress proxy."),
     [L("De onde sai o pedido do webhook, e o que existe nessa rede?", "Where does the webhook request leave from, and what lives on that network?"), L("O que importa é o IP resolvido, não o texto da URL.", "What matters is the resolved IP, not the URL text.")]),
   bancada(L("Configure o receptor de webhooks da Ribeira para passar na auditoria da Dona Ruth.", "Configure the Ribeira webhook receiver to pass Dona Ruth's audit."),
     [("base", L("Bytes usados no HMAC", "Bytes used for the HMAC"), [("json", L("JSON re-serializado", "re-serialised JSON")), ("cru", L("corpo cru, como chegou", "raw body, as received"))]),
      ("tempo", L("Timestamp t", "Timestamp t"), [("ignorar", L("ignorar", "ignore")), ("5min", L("recusar se |agora − t| > 5 min", "reject if |now − t| > 5 min")), ("3d", L("recusar se |agora − t| > 3 dias", "reject if |now − t| > 3 days"))]),
      ("compara", L("Comparação", "Comparison"), [("igual", L("==", "==")), ("constante", L("hmac.compare_digest", "hmac.compare_digest"))]),
      ("segredo", L("Segredos aceitos", "Accepted secrets"), [("um", L("só o atual", "current only")), ("dois", L("atual e anterior, por 24 h depois da troca", "current and previous, for 24 h after rotation"))])],
     {"base": "json", "tempo": "ignorar", "compara": "igual", "segredo": "um"},
     [teste(L("Pagamento com acento e decimal", "Payment with accent and decimal"), "POST /webhooks/ribeira\nRibeira-Assinatura: t=1797850800,v1=5f2c…\n{\"colonia\":\"Formosa do Ribeirão\",\"valor\":10.50}",
        [caso({"base": "cru"}, "200 OK · pagamento #P-5521 registrado", True),
         caso({}, "401 Unauthorized · assinatura não confere  ← evento legítimo recusado", False)]),
      teste(L("Replay de 3 dias atrás", "Replay from 3 days ago"), "POST /webhooks/ribeira  (cópia exata capturada em 18/12)\nRibeira-Assinatura: t=1797591600,v1=a91e…",
        [caso({"base": "json"}, L("401 · assinatura não confere (pelo motivo errado: o corpo re-serializado não bate)", "401 · signature mismatch (for the wrong reason: the re-serialised body doesn't match)"), True),
         caso({"tempo": "5min"}, L("400 · timestamp fora da tolerância (259.200 s)", "400 · timestamp outside tolerance (259,200 s)"), True),
         caso({}, L("200 OK · +40 sementes creditadas de novo na conta da Formosa", "200 OK · +40 seeds credited again to Formosa's account"), False)]),
      teste(L("Troca de segredo às 10:00", "Secret rotation at 10:00"), "10:00 Atlas e Ribeira trocam o segredo\n10:00–10:15 servidores da Ribeira ainda assinam com o antigo",
        [caso({"segredo": "dois"}, L("200 · assinatura confere com o segredo anterior · nenhum evento perdido", "200 · signature matches the previous secret · no events lost"), True),
         caso({}, L("15 min de 401 · 1.340 pagamentos na fila de reentrega da Ribeira", "15 min of 401s · 1,340 payments in Ribeira's redelivery queue"), False)]),
      teste(L("Ataque de tempo na auditoria", "Timing attack in the audit"), "2 milhões de pedidos com v1 forjado, medindo o tempo de cada 401",
        [caso({"compara": "constante"}, L("Tempo igual para qualquer palpite · nada a aprender", "Same time for any guess · nothing to learn"), True),
         caso({}, L("Palpites com o 1º caractere certo demoram mais · prefixo da assinatura descoberto", "Guesses with the right first character take longer · signature prefix discovered"), False)])],
     {"base": "cru", "tempo": "5min", "compara": "constante", "segredo": "dois"},
     L("Corpo **cru** para a conta bater; **5 minutos** de tolerância contra replay (3 dias deixa a cópia antiga passar, e as reentregas legítimas já vêm com `t` novo); **tempo constante** para não vazar a assinatura; e **dois segredos** durante a troca, para a rotação não derrubar eventos.", "The **raw** body so the maths matches; a **5-minute** tolerance against replay (3 days lets the old copy through, and legitimate redeliveries already carry a new `t`); **constant time** so the signature doesn't leak; and **two secrets** during rotation, so the switch doesn't drop events."),
     [L("Repare no teste do replay: o JSON re-serializado \"passa\" por acidente. Ele quebra outro teste.", "Look at the replay test: the re-serialised JSON \"passes\" by accident. It breaks another test."), L("Cru, 5 min, compare_digest, atual e anterior.", "Raw, 5 min, compare_digest, current and previous.")])],
  escolha(L("Agora a Atlas recebe webhooks do GitHub, que assina com `X-Hub-Signature-256: sha256=…` sobre o corpo, **sem** timestamp. Como se proteger de replay?", "Atlas now receives GitHub webhooks, signed with `X-Hub-Signature-256: sha256=…` over the body, **without** a timestamp. How do you protect against replay?"),
     [(L("Não há como: sem timestamp, qualquer cópia capturada sempre passa", "There's no way: without a timestamp, any captured copy always passes"), False,
       L("Há um identificador único por entrega que resolve.", "There's a unique per-delivery identifier that solves it.")),
      (L("Guardar o `X-GitHub-Delivery` e recusar um id já visto", "Store `X-GitHub-Delivery` and reject an id already seen"), True,
       L("Isso: a cópia repetida traz o mesmo id e é descartada.", "Right: the replayed copy carries the same id and is discarded.")),
      (L("Conferir se o IP de origem é de um servidor do GitHub", "Check that the source IP belongs to a GitHub server"), False,
       L("Ajuda como camada extra, mas não distingue uma entrega legítima de uma repetida pelo caminho.", "It helps as an extra layer, but doesn't tell a legitimate delivery from one replayed along the way."))],
     L("Sem timestamp assinado, a defesa contra replay é a **deduplicação** pelo id de entrega. O GUID se mantém na reentrega (manual, pelo painel ou pela API; o GitHub não reentrega sozinho), então a deduplicação por ele cobre replay e reentrega, o assunto da próxima missão.", "Without a signed timestamp, the replay defence is **deduplication** by delivery id. The GUID stays the same on redelivery (manual, via the UI or API; GitHub doesn't redeliver automatically), so deduplicating on it covers both replay and redelivery, the subject of the next mission."),
     [L("O que muda entre duas entregas diferentes e é igual numa cópia?", "What differs between two deliveries but is identical in a copy?"), L("O GitHub manda um GUID por entrega num cabeçalho.", "GitHub sends a GUID per delivery in a header.")]),
  L("Confira o HMAC sobre o **corpo cru**, com **timestamp** na conta, **tempo constante** e um segredo **por parceiro**.", "Check the HMAC over the **raw body**, with a **timestamp** in it, **constant time** and one secret **per partner**."),
  [escolha(L("Sobre quais bytes o receptor calcula o HMAC?", "Over which bytes does the receiver compute the HMAC?"),
     [(L("O corpo exatamente como chegou", "The body exactly as it arrived"), True, L("Isso: os mesmos bytes que o emissor assinou.", "Right: the same bytes the sender signed.")),
      (L("O JSON depois de interpretado", "The JSON after parsing"), False, L("Re-serializar muda os bytes.", "Re-serialising changes the bytes.")),
      (L("Só o campo `id` do evento", "Only the event's `id` field"), False, L("Deixaria o resto do corpo sem proteção.", "It would leave the rest of the body unprotected."))],
     L("Bytes crus, antes do `json.loads`.", "Raw bytes, before `json.loads`."), [L("O emissor assinou o quê?", "What did the sender sign?"), L("Exatamente os bytes enviados.", "Exactly the bytes sent.")])],
  resumo=L("Webhooks legítimos são recusados e um evento antigo repetido foi aceito.", "Legitimate webhooks are rejected and a replayed old event was accepted.")))

M.append(missao("m09b", 9, L("O evento que chegou antes da causa", "The event that arrived before its cause"), "ruth",
  L("A Ribeira manda `pedido.atualizado`. Às 16:00:01 sai a versão 2 do pedido ped_4512 (status `pago`) e às 16:00:02 a versão 3 (status `enviado`). A Atlas recebe a v3 às 16:00:03, mas a v2 demorou no caminho e chega às 16:00:09. O pedido fica `pago` no banco, e a colônia cliente vê o pedido \"voltar no tempo\". No mesmo dia, o evento evt_9a1 baixou o estoque duas vezes: o receptor levou 12 s para processar, e a Ribeira desiste em 10 s e reentrega.",
    "Ribeira sends `pedido.atualizado`. At 16:00:01 version 2 of order ped_4512 goes out (status `pago`) and at 16:00:02 version 3 (status `enviado`). Atlas receives v3 at 16:00:03, but v2 was delayed on the way and arrives at 16:00:09. The order ends up `pago` in the database, and the customer colony sees the order \"go back in time\". The same day, event evt_9a1 lowered stock twice: the receiver took 12 s to process it, and Ribeira gives up after 10 s and redelivers."),
  L("Webhooks são entregues **pelo menos uma vez** e **sem garantia de ordem**. Se o receptor responde 5xx ou passa do timeout do emissor, o emissor reentrega, muitas vezes por dias, com backoff. Por isso: **deduplique pelo id do evento**, guardando os ids processados por mais tempo que a janela de reentregas. Para a ordem, compare a **versão** (ou `updated_at`) do recurso e ignore o que for mais velho que o que você já tem; ou use **eventos finos**, que só dizem \"o pedido X mudou\", e busque o estado atual na API. E responda **2xx rápido**: grave o evento de forma durável (numa fila) e processe depois; só responda 2xx depois de gravar.",
    "Webhooks are delivered **at least once** and **with no ordering guarantee**. If the receiver replies 5xx or exceeds the sender's timeout, the sender redelivers, often for days, with backoff. So: **deduplicate by event id**, keeping processed ids for longer than the redelivery window. For ordering, compare the resource's **version** (or `updated_at`) and ignore anything older than what you already have; or use **thin events**, which only say \"order X changed\", and fetch the current state from the API. And reply **2xx fast**: store the event durably (on a queue) and process it later; only reply 2xx once it's stored."),
  [termo(L("Deduplicação", "Deduplication"), L("Guardar os ids de evento já processados e ignorar quando um deles aparece de novo.", "Keeping the ids of processed events and ignoring any that show up again.")),
   termo(L("Evento fino", "Thin event"), L("Evento que só traz o tipo e o id do recurso; o receptor busca o estado atual na API.", "An event carrying only the type and the resource id; the receiver fetches the current state from the API.")),
   termo(L("Versão do recurso", "Resource version"), L("Número que cresce a cada mudança do recurso e permite saber qual estado é mais novo.", "A number that grows with each change to the resource and shows which state is newer."))],
  [escolha(L("Olhe o log do evt_9a1. Qual é a causa da baixa dupla no estoque?", "Look at the evt_9a1 log. What caused the double stock reduction?"),
     [(L("O receptor passou do timeout da Ribeira, ela reentregou e ele processou de novo", "The receiver overran Ribeira's timeout, so it redelivered and was processed again"), True,
       L("Isso: o mesmo id chegou duas vezes, e o receptor não guardava os ids processados.", "Right: the same id arrived twice, and the receiver wasn't keeping processed ids.")),
      (L("A Ribeira tem um bug e gerou dois eventos para a mesma baixa de estoque", "Ribeira has a bug and generated two separate events for the same stock reduction"), False,
       L("Os dois pedidos têm o mesmo `evt_9a1`: é o mesmo evento entregue duas vezes, não dois eventos.", "Both requests carry the same `evt_9a1`: it's the same event delivered twice, not two events.")),
      (L("A transação do estoque foi confirmada duas vezes por causa de isolamento fraco no banco", "The stock transaction committed twice because of weak isolation in the database"), False,
       L("Foram dois pedidos HTTP, cada um com sua transação. O problema começa antes do banco.", "There were two HTTP requests, each with its own transaction. The problem starts before the database."))],
     L("Do lado da Ribeira, 10 s sem resposta é falha, então ela reentrega. Do lado da Atlas, o primeiro processamento terminou com sucesso. Resultado: duas baixas. As duas correções são **responder rápido** (gravar e processar depois) e **deduplicar pelo id**.", "From Ribeira's side, 10 s without a reply is a failure, so it redelivers. On Atlas's side, the first run finished successfully. Result: two reductions. The two fixes are **reply quickly** (store and process later) and **deduplicate by id**."),
     [L("Compare o id do evento nas duas linhas.", "Compare the event id on the two lines."), L("O que a Ribeira concluiu às 10:00:10?", "What did Ribeira conclude at 10:00:10?")],
     contexto=troca(L("Log do receptor e da Ribeira", "Receiver and Ribeira log"), "10:00:00 ribeira → POST /webhooks/ribeira evt_9a1 estoque.baixa semente×40\n10:00:00 atlas   início processamento evt_9a1\n10:00:10 ribeira timeout (10 s) → agenda reentrega em 30 s\n10:00:12 atlas   evt_9a1 concluído · estoque 500 → 460 · 200 OK (ninguém ouviu)\n10:00:40 ribeira → POST /webhooks/ribeira evt_9a1 (tentativa 2)\n10:00:52 atlas   evt_9a1 concluído · estoque 460 → 420 · 200 OK")),
   numero(L("A Ribeira reentrega um evento que falhou nestes intervalos, cada um contado a partir da tentativa anterior: 1 min, 5 min, 30 min, 2 h, 8 h e 24 h. Por pelo menos quantas **horas** a Atlas precisa guardar o id de um evento processado para pegar até a última reentrega?", "Ribeira redelivers a failed event at these intervals, each counted from the previous attempt: 1 min, 5 min, 30 min, 2 h, 8 h and 24 h. For at least how many **hours** must Atlas keep a processed event id to catch even the last redelivery?"),
     34.6, L("Some tudo: 1 + 5 + 30 = 36 min; 2 h + 8 h + 24 h = 34 h. Total 34 h 36 min = **34,6 h**. Na prática, arredonde para cima com folga (48 h ou 7 dias): guardar um id custa pouco, e uma reentrega manual pelo painel do parceiro pode vir depois.", "Add it all up: 1 + 5 + 30 = 36 min; 2 h + 8 h + 24 h = 34 h. Total 34 h 36 min = **34.6 h**. In practice, round up generously (48 h or 7 days): keeping an id is cheap, and a manual redelivery from the partner's dashboard may come later."),
     [L("Os intervalos são acumulados: some todos.", "The intervals are cumulative: add them all."), L("36 minutos são 0,6 h.", "36 minutes is 0.6 h.")], unidade="h", tolerancia=0.02,
     dica_erro=L("Converta os minutos: 36 min = 0,6 h. Some às 34 h.", "Convert the minutes: 36 min = 0.6 h. Add to the 34 h.")),
   escolha(L("Para o caso do ped_4512, que voltou de `enviado` para `pago`, qual correção a Dona Ruth aceita?", "For order ped_4512, which went back from `enviado` to `pago`, which fix does Dona Ruth accept?"),
     [(L("Processar os eventos na ordem em que chegam, com um único worker", "Process the events in arrival order, with a single worker"), False,
       L("A ordem de chegada já estava errada: v3 chegou antes da v2. Um worker só aplicaria a mesma ordem errada.", "Arrival order was already wrong: v3 arrived before v2. A single worker would apply the same wrong order.")),
      (L("Comparar a versão do evento com a guardada e ignorar a mais velha", "Compare the event's version with the stored one and ignore the older"), True,
       L("Isso: com v3 gravada, a v2 que chega depois é descartada.", "Right: with v3 stored, the v2 that arrives later is discarded.")),
      (L("Esperar 30 s antes de aplicar cada evento, para dar tempo de os atrasados chegarem", "Wait 30 s before applying each event, to give late ones time to arrive"), False,
       L("Atrasa tudo e não garante nada: uma reentrega pode chegar horas depois.", "It delays everything and guarantees nothing: a redelivery can arrive hours later."))],
     L("A ordem de entrega não é confiável, mas a **versão do recurso** é. Grave a versão junto com o estado e só aplique um evento se a versão dele for maior. A outra saída é buscar o estado atual na API ao receber qualquer evento.", "Delivery order isn't reliable, but the **resource version** is. Store the version with the state and only apply an event if its version is higher. The other option is to fetch the current state from the API on any event."),
     [L("Que informação no evento diz qual estado é o mais novo?", "What information in the event says which state is newest?"), L("A v2 chega quando a v3 já está gravada.", "v2 arrives when v3 is already stored.")]),
   classificar(L("O banco tem ped_4512 na **versão 5**, e o evento evt_c7 já foi processado. Chegam estes eventos. O que o receptor faz com cada um?", "The database has ped_4512 at **version 5**, and event evt_c7 has already been processed. These events arrive. What does the receiver do with each?"),
     [("aplicar", L("Aplicar", "Apply")), ("ignorar", L("Ignorar (responder 200)", "Ignore (reply 200)"))],
     [(L("evt_d2 · ped_4512 · versão 6", "evt_d2 · ped_4512 · version 6"), "aplicar"),
      (L("evt_b9 · ped_4512 · versão 4", "evt_b9 · ped_4512 · version 4"), "ignorar"),
      (L("evt_c7 · ped_4512 · versão 5 (reentrega)", "evt_c7 · ped_4512 · version 5 (redelivery)"), "ignorar"),
      (L("evt_e4 · ped_4512 · versão 8", "evt_e4 · ped_4512 · version 8"), "aplicar"),
      (L("evt_f1 · ped_9001 · versão 1 (pedido novo)", "evt_f1 · ped_9001 · version 1 (new order)"), "aplicar")],
     L("Versão maior que a guardada: aplica (mesmo pulando a 7, o estado da 8 é o mais novo). Versão menor ou igual, ou id já processado: ignora, mas responde **200**, senão o emissor reentrega à toa. Recurso que não existe: aplica a versão 1.", "Version higher than stored: apply (even skipping 7, version 8's state is the newest). Lower or equal version, or an id already processed: ignore, but reply **200**, or the sender will redeliver for nothing. A resource that doesn't exist yet: apply version 1."),
     [L("Compare cada versão com a 5 e olhe se o id já foi visto.", "Compare each version with 5 and check whether the id has been seen."), L("Ignorar não é responder erro: é 200 sem efeito.", "Ignoring isn't replying with an error: it's a 200 with no effect.")]),
   escolha(L("A Ribeira oferece eventos **finos**: `{\"id\":\"evt_h3\",\"tipo\":\"pedido.atualizado\",\"dados\":{\"id\":\"ped_4512\"}}`. O receptor chama `GET /pedidos/ped_4512` na API da Ribeira. Qual é o custo principal dessa escolha?", "Ribeira offers **thin** events: `{\"id\":\"evt_h3\",\"tipo\":\"pedido.atualizado\",\"dados\":{\"id\":\"ped_4512\"}}`. The receiver calls `GET /pedidos/ped_4512` on Ribeira's API. What's the main cost of this choice?"),
     [(L("A ordem dos eventos volta a importar, porque o GET pode trazer estado velho", "Event order matters again, because the GET may return stale state"), False,
       L("É o contrário: o GET traz o estado atual, então a ordem deixa de importar.", "It's the other way round: the GET returns the current state, so order stops mattering.")),
      (L("Uma chamada a mais por evento, que conta no limite de taxa da API do parceiro", "One extra call per event, which counts against the partner API's rate limit"), True,
       L("Isso: num pico de eventos, o receptor pode levar 429 da Ribeira.", "Right: in a burst of events, the receiver may get 429s from Ribeira.")),
      (L("A assinatura HMAC deixa de proteger, porque o corpo não tem os dados", "The HMAC signature stops protecting anything, because the body has no data"), False,
       L("A assinatura continua provando que o aviso veio da Ribeira; e o GET é autenticado.", "The signature still proves the notice came from Ribeira; and the GET is authenticated."))],
     L("Evento fino troca **ordem e frescor** por **mais chamadas**. O estado vem sempre atual da fonte, mas cada evento custa um GET, que entra no limite de taxa. Em pico, agrupe: vários eventos do mesmo pedido na fila viram um GET só.", "Thin events trade **ordering and freshness** for **more calls**. State always comes fresh from the source, but each event costs a GET, which counts towards the rate limit. Under a burst, coalesce: several events for the same order on the queue become a single GET."),
     [L("O que o receptor precisa fazer a mais para cada evento?", "What extra work does the receiver do for each event?"), L("Essa chamada extra tem um limite do outro lado.", "That extra call has a limit on the other side.")]),
   numero(L("Hoje o receptor processa dentro do pedido HTTP. Chegam 20.000 eventos por dia e 5% levam mais que os 10 s de timeout da Ribeira. Sem deduplicação, quantas baixas duplicadas de estoque por dia isso causa, contando uma reentrega para cada evento lento?", "Today the receiver processes inside the HTTP request. 20,000 events arrive per day and 5% take longer than Ribeira's 10 s timeout. Without deduplication, how many duplicate stock reductions per day does that cause, counting one redelivery per slow event?"),
     1000, L("20.000 × 0,05 = **1.000** reentregas por dia, e cada uma baixa o estoque de novo. Respondendo 2xx em milissegundos, depois de gravar na fila, o timeout quase nunca estoura; com deduplicação, a reentrega que ainda escapar não tem efeito.", "20,000 × 0.05 = **1,000** redeliveries a day, and each one lowers stock again. Replying 2xx within milliseconds, after storing on the queue, the timeout almost never fires; with deduplication, any redelivery that still slips through has no effect."),
     [L("Quantos eventos passam de 10 s?", "How many events exceed 10 s?"), L("5% de 20.000.", "5% of 20,000.")], tolerancia=0.01,
     dica_erro=L("Calcule 5% de 20.000.", "Work out 5% of 20,000.")),
   bancada(L("Configure o receptor de `pedido.atualizado` para passar nos cinco casos da semana de incidentes.", "Configure the `pedido.atualizado` receiver to pass the five cases from incident week."),
     [("dedup", L("Deduplicação por id do evento", "Deduplication by event id"), [("sem", L("sem", "none")), ("1h", L("guardar ids por 1 h", "keep ids for 1 h")), ("7d", L("guardar ids por 7 dias", "keep ids for 7 days"))]),
      ("ordem", L("Estado do pedido", "Order state"), [("aplicar", L("aplicar o que veio no evento", "apply what came in the event")), ("versao", L("aplicar só se a versão for maior", "apply only if the version is higher")), ("buscar", L("buscar o estado atual na API", "fetch current state from the API"))]),
      ("proc", L("Processamento", "Processing"), [("inline", L("processar e depois responder", "process, then reply")), ("fila", L("gravar na fila, responder, processar depois", "store on the queue, reply, process later"))]),
      ("falha", L("Se não conseguir gravar na fila", "If it can't store on the queue"), [("200", L("responder 200 mesmo assim", "reply 200 anyway")), ("503", L("responder 503", "reply 503"))])],
     {"dedup": "sem", "ordem": "aplicar", "proc": "inline", "falha": "200"},
     [teste(L("Reentrega 30 s depois", "Redelivery 30 s later"), "evt_9a1 estoque.baixa ×40 · chega de novo às 10:00:40",
        [caso({"dedup": "sem"}, L("Estoque 460 → 420  ← baixa dupla", "Stock 460 → 420  ← double reduction"), False),
         caso({}, L("evt_9a1 já processado → 200, sem efeito", "evt_9a1 already processed → 200, no effect"), True)]),
      teste(L("Reentrega 34 h depois (queda da Atlas)", "Redelivery 34 h later (Atlas outage)"), "evt_a40 estoque.baixa ×12 · tentativa 7, 34 h após a primeira",
        [caso({"dedup": "7d"}, L("evt_a40 já processado → 200, sem efeito", "evt_a40 already processed → 200, no effect"), True),
         caso({}, L("Id não encontrado (já expirou ou nunca foi guardado) · estoque baixado de novo", "Id not found (expired or never stored) · stock lowered again"), False)]),
      teste(L("Versão 3 antes da versão 2", "Version 3 before version 2"), "16:00:03 ped_4512 v3 enviado\n16:00:09 ped_4512 v2 pago",
        [caso({"ordem": "aplicar"}, L("ped_4512 = pago  ← voltou no tempo", "ped_4512 = pago  ← went back in time"), False),
         caso({"ordem": "versao"}, L("v2 < v3 → ignorado · ped_4512 = enviado", "v2 < v3 → ignored · ped_4512 = enviado"), True),
         caso({}, L("GET /pedidos/ped_4512 → enviado · ped_4512 = enviado", "GET /pedidos/ped_4512 → enviado · ped_4512 = enviado"), True)]),
      teste(L("Evento que leva 12 s para processar", "Event that takes 12 s to process"), "evt_b77 · timeout da Ribeira: 10 s",
        [caso({"proc": "fila"}, L("200 OK em 40 ms · processado pelo worker em 12 s", "200 OK in 40 ms · processed by the worker in 12 s"), True),
         caso({}, L("Ribeira: timeout em 10 s → reentrega · 3 dias assim e o endpoint é desativado", "Ribeira: timeout at 10 s → redelivery · 3 days of this and the endpoint is disabled"), False)]),
      teste(L("Fila fora do ar por 2 minutos", "Queue down for 2 minutes"), "evt_c19 chega às 18:00:30 · fila indisponível das 18:00 às 18:02",
        [caso({"proc": "fila", "falha": "503"}, L("503 → a Ribeira reentrega às 18:01:30 e às 18:06:30 · gravado na 2ª reentrega", "503 → Ribeira redelivers at 18:01:30 and 18:06:30 · stored on the 2nd redelivery"), True),
         caso({"proc": "fila"}, L("200 OK, mas nada foi gravado · evt_c19 perdido para sempre", "200 OK, but nothing was stored · evt_c19 lost forever"), False),
         caso({}, L("Processamento direto falha no meio · 500 com stack trace · reentrega em 1 min", "Direct processing fails midway · 500 with stack trace · redelivery in 1 min"), False)])],
     {"dedup": "7d", "ordem": "versao", "proc": "fila", "falha": "503"},
     L("**Dedup** com prazo maior que as reentregas (1 h não cobre a tentativa de 34 h), com o id do evento gravado **na mesma transação** da baixa de estoque: se o processo cair entre a baixa e o registro do id, a reentrega baixa de novo; **versão** (ou busca do estado atual) contra a ordem trocada; **fila** para responder em milissegundos; e **2xx só depois de gravar**: se não gravou, 503 faz o parceiro tentar de novo. Responder 200 sem ter gravado é perder o evento em silêncio.", "**Dedup** for longer than the redeliveries (1 h doesn't cover the 34 h attempt), with the event id saved **in the same transaction** as the stock reduction: if the process dies between the reduction and recording the id, the redelivery lowers stock again; **version** (or fetching current state) against reordering; a **queue** to reply within milliseconds; and **2xx only after storing**: if it wasn't stored, a 503 makes the partner try again. Replying 200 without storing loses the event silently."),
     [L("Para cada teste: o problema é repetição, ordem, demora ou perda?", "For each test: is the problem repetition, order, slowness or loss?"), L("7 dias, versão, fila, e 503 quando não gravar.", "7 days, version, queue, and 503 when it can't store.")])],
  escolha(L("Um parceiro novo só manda eventos finos. A API dele limita a Atlas a 100 pedidos por minuto. Numa promoção chegam 3.000 eventos em 1 minuto, sobre 400 pedidos diferentes. O que o worker deve fazer?", "A new partner only sends thin events. Its API limits Atlas to 100 requests per minute. During a promotion, 3,000 events arrive in 1 minute, about 400 different orders. What should the worker do?"),
     [(L("Fazer um GET por evento o mais rápido possível, e repetir os 429 na hora", "Do one GET per event as fast as possible, and retry the 429s immediately"), False,
       L("3.000 GETs contra um limite de 100 por minuto: quase tudo vira 429, e repetir na hora piora.", "3,000 GETs against a limit of 100 a minute: almost everything becomes a 429, and retrying immediately makes it worse.")),
      (L("Agrupar por pedido e fazer um GET por pedido, no ritmo do limite", "Group by order and do one GET per order, at the limit's pace"), True,
       L("Isso: 400 GETs em 4 minutos, cada um trazendo o estado mais novo.", "Right: 400 GETs over 4 minutes, each fetching the newest state.")),
      (L("Responder 503 aos eventos acima de 100 por minuto, para o parceiro reentregar depois", "Reply 503 to events above 100 a minute, so the partner redelivers later"), False,
       L("Transforma o seu limite em falhas de entrega e arrisca o endpoint ser desativado.", "It turns your limit into delivery failures and risks the endpoint being disabled."))],
     L("Com eventos finos, o que importa é **qual recurso mudou**, não quantas vezes. Juntar os eventos por recurso na fila reduz 3.000 avisos a 400 consultas, que o worker faz no ritmo que o limite permite, sem atrasar a resposta 2xx do webhook.", "With thin events, what matters is **which resource changed**, not how many times. Grouping events by resource on the queue cuts 3,000 notices to 400 lookups, which the worker does at the pace the limit allows, without delaying the webhook's 2xx reply."),
     [L("Dez eventos do mesmo pedido precisam de dez GETs?", "Do ten events for the same order need ten GETs?"), L("400 pedidos a 100 por minuto.", "400 orders at 100 a minute.")]),
  L("Webhook chega **repetido e fora de ordem**: deduplique pelo id, compare a versão e responda **2xx só depois de gravar**.", "Webhooks arrive **repeated and out of order**: deduplicate by id, compare the version and reply **2xx only after storing**."),
  [escolha(L("O receptor demora mais que o timeout do emissor. O que acontece?", "The receiver takes longer than the sender's timeout. What happens?"),
     [(L("O emissor espera o tempo que for preciso", "The sender waits as long as it takes"), False, L("O emissor tem um timeout e desiste.", "The sender has a timeout and gives up.")),
      (L("O emissor reentrega o mesmo evento", "The sender redelivers the same event"), True, L("Isso: para ele, foi uma falha.", "Right: to it, that was a failure.")),
      (L("O evento é descartado sem reentrega", "The event is discarded with no redelivery"), False, L("Emissores com reentrega tentam de novo.", "Senders with redelivery try again."))],
     L("Timeout no emissor = reentrega; responda rápido e deduplique.", "Sender timeout = redelivery; reply fast and deduplicate."), [L("Para o emissor, sem resposta é sucesso ou falha?", "To the sender, is no reply success or failure?"), L("Falha gera nova tentativa.", "Failure triggers another attempt.")]),
   escolha(L("Um evento chega com versão 4, e o banco já tem a versão 6. O que fazer?", "An event arrives with version 4, and the database already has version 6. What to do?"),
     [(L("Responder 409 Conflict", "Reply 409 Conflict"), False, L("O emissor trataria como falha e reentregaria.", "The sender would treat it as a failure and redeliver.")),
      (L("Aplicar, porque chegou por último", "Apply it, because it arrived last"), False, L("Chegar por último não é ser mais novo.", "Arriving last isn't being newer.")),
      (L("Ignorar e responder 200", "Ignore it and reply 200"), True, L("Isso: é velho, e o emissor não precisa repetir.", "Right: it's old, and the sender needn't retry."))],
     L("Versão menor: ignore com 200.", "Lower version: ignore with a 200."), [L("Qual é mais nova, 4 ou 6?", "Which is newer, 4 or 6?"), L("E o que um erro faria o emissor fazer?", "And what would an error make the sender do?")])],
  resumo=L("Um evento atrasado fez um pedido voltar no tempo, e uma reentrega baixou o estoque duas vezes.", "A delayed event made an order go back in time, and a redelivery lowered stock twice.")))

# ---------- m09c · Oficina (a pessoa escreve o receptor de webhooks) ----------
_AGORA_S = 1797850800  # o relógio da oficina começa aqui (ctx.agora() / 1000)
_NOVO, _ANTIGO = "whsec_novo_7f3a", "whsec_antigo_19c2"

def _ribeira(corpo, segredo=_NOVO, t=_AGORA_S, t_assinado=None, cabecalho=None):
    """POST assinado como a Ribeira assina: HMAC-SHA256 de t + "." + corpo cru"""
    if cabecalho is None:
        ts = t if t_assinado is None else t_assinado
        cabecalho = f"t={t},v1={_hmac_hex(segredo, f'{ts}.{corpo}')}"
    cab = {"Ribeira-Assinatura": cabecalho} if cabecalho else {}
    return {"metodo": "POST", "rota": "/webhooks/ribeira", "cabecalhos": cab, "corpo": corpo}

_EVT701 = '{"id": "evt_701", "tipo": "pagamento.confirmado", "pedido": "ped_4512", "sementes": 40}'
_D9 = {"segredos": [_NOVO, _ANTIGO]}

_M09C_ASSIN_INICIAL = r"""function tratar(pedido, ctx) {
  // O receptor do Tico (18% de 401 desde segunda)
  const cab = pedido.cabecalhos["ribeira-assinatura"];
  const t = cab.split(",")[0].slice(2);
  const v1 = cab.split(",")[1].slice(3);
  const esperada = ctx.hmacSha256Hex(ctx.dados.segredos[0], t + "." + JSON.stringify(pedido.corpo));
  if (esperada !== v1) return { status: 401 };
  // TODO: tolerância de 300 s, segredo antigo na rotação, tempo constante
  return { status: 200, corpo: { recebido: true } };
}
"""

_M09C_ASSIN_SOLUCAO = r"""const TOLERANCIA_S = 300;

function lerAssinatura(cabecalho) {
  const partes = {};
  for (const item of (cabecalho || "").split(",")) {
    const i = item.indexOf("=");
    if (i > 0) partes[item.slice(0, i).trim()] = item.slice(i + 1).trim();
  }
  return partes;
}

function tratar(pedido, ctx) {
  const { t, v1 } = lerAssinatura(pedido.cabecalhos["ribeira-assinatura"]);
  if (!v1 || !/^\d+$/.test(t || "")) return { status: 401, corpo: { erro: "assinatura ausente ou malformada" } };
  if (Math.abs(ctx.agora() / 1000 - Number(t)) > TOLERANCIA_S) return { status: 401, corpo: { erro: "fora da tolerância" } };

  const assinado = t + "." + pedido.corpoCru; // os bytes que chegaram, nunca o JSON re-serializado
  const confere = ctx.dados.segredos.some((s) => ctx.iguaisTempoConstante(ctx.hmacSha256Hex(s, assinado), v1));
  if (!confere) return { status: 401, corpo: { erro: "assinatura não confere" } };

  return { status: 200, corpo: { recebido: true } };
}
"""

_OK401 = {"status": 401}

def _evt(id, versao, status, pedido="ped_4512"):
    return '{"id": "%s", "tipo": "pedido.atualizado", "pedido": "%s", "versao": %d, "status": "%s"}' % (id, pedido, versao, status)

_D9D = {"segredos": [_NOVO], "vistos": {}, "pedidos": {"ped_4512": {"versao": 1, "status": "criado"}}, "fila": []}

_ASSINATURA_PRONTA = r"""// Pronto e testado no passo anterior: não precisa mexer.
function assinaturaValida(pedido, ctx) {
  const partes = {};
  for (const item of (pedido.cabecalhos["ribeira-assinatura"] || "").split(",")) {
    const i = item.indexOf("=");
    if (i > 0) partes[item.slice(0, i).trim()] = item.slice(i + 1).trim();
  }
  if (!partes.v1 || !/^\d+$/.test(partes.t || "")) return false;
  if (Math.abs(ctx.agora() / 1000 - Number(partes.t)) > 300) return false;
  const assinado = partes.t + "." + pedido.corpoCru;
  return ctx.dados.segredos.some((s) => ctx.iguaisTempoConstante(ctx.hmacSha256Hex(s, assinado), partes.v1));
}
"""

_M09C_DEDUP_INICIAL = _ASSINATURA_PRONTA + r"""
function tratar(pedido, ctx) {
  if (!assinaturaValida(pedido, ctx)) return { status: 401 };
  const evento = pedido.corpo;
  // TODO: a Ribeira reentrega o mesmo id; eventos chegam fora de ordem
  ctx.dados.pedidos[evento.pedido] = { versao: evento.versao, status: evento.status };
  ctx.dados.fila.push(evento); // baixa de estoque e aviso à colônia: trabalho lento, vai para a fila
  return { status: 200, corpo: { resultado: "aceito" } };
}
"""

_M09C_DEDUP_SOLUCAO = _ASSINATURA_PRONTA + r"""
function tratar(pedido, ctx) {
  if (!assinaturaValida(pedido, ctx)) return { status: 401 }; // 1) nada antes da assinatura
  const evento = pedido.corpo;
  if (!evento || !evento.id || !evento.pedido) return { status: 400, corpo: { erro: "evento ilegível" } };

  if (ctx.dados.vistos[evento.id]) return { status: 200, corpo: { resultado: "duplicado" } }; // 2) reentrega
  ctx.dados.vistos[evento.id] = ctx.agora();

  const atual = ctx.dados.pedidos[evento.pedido];
  if (atual && evento.versao <= atual.versao) {
    return { status: 200, corpo: { resultado: "versão antiga ignorada" } }; // 3) chegou atrasado
  }
  ctx.dados.pedidos[evento.pedido] = { versao: evento.versao, status: evento.status };
  ctx.dados.fila.push(evento); // 4) o lento vai para a fila
  return { status: 200, corpo: { resultado: "aceito" } };          // 5) 2xx rápido
}
"""

_SEG_NORTE = "whsec_norte_55d0"
_EST = '{"produto": "semente", "estoque": 14, "minimo": 50}'
_PING = '{"zen": "Formiga que pergunta não se perde."}'

def _norte(corpo, entrega, evento="estoque.baixo", assinatura=None):
    if assinatura is None: assinatura = "sha256=" + _hmac_hex(_SEG_NORTE, corpo)
    return {"metodo": "POST", "rota": "/webhooks/norte", "corpo": corpo,
            "cabecalhos": {"Norte-Assinatura-256": assinatura, "Norte-Entrega": entrega, "Norte-Evento": evento}}

_D9T = {"segredo": _SEG_NORTE, "entregas": {}, "fila": []}

_M09C_TRANSF_INICIAL = r"""function tratar(pedido, ctx) {
  // TODO: conferir Norte-Assinatura-256 e deduplicar por Norte-Entrega
  ctx.dados.fila.push({ evento: pedido.cabecalhos["norte-evento"], dados: pedido.corpo });
  return { status: 200, corpo: { resultado: "aceito" } };
}
"""

_M09C_TRANSF_SOLUCAO = r"""function tratar(pedido, ctx) {
  const recebida = pedido.cabecalhos["norte-assinatura-256"] || "";
  if (!recebida.startsWith("sha256=")) return { status: 401 };
  const esperada = "sha256=" + ctx.hmacSha256Hex(ctx.dados.segredo, pedido.corpoCru);
  if (!ctx.iguaisTempoConstante(esperada, recebida)) return { status: 401 };

  const entrega = pedido.cabecalhos["norte-entrega"];
  if (!entrega) return { status: 400, corpo: { erro: "falta Norte-Entrega" } };
  if (ctx.dados.entregas[entrega]) return { status: 200, corpo: { resultado: "duplicada" } };
  ctx.dados.entregas[entrega] = ctx.agora();

  const evento = pedido.cabecalhos["norte-evento"];
  if (evento === "ping") return { status: 200, corpo: { resultado: "pong" } };
  ctx.dados.fila.push({ entrega, evento, dados: pedido.corpo });
  return { status: 200, corpo: { resultado: "aceito" } };
}
"""

M.append(missao("m09c", 9, L("O receptor inteiro", "The whole receiver"), "ada",
  L("Segunda, 07:45. A Ribeira avisou: hoje às 09:00 o segredo de assinatura troca de `whsec_antigo_19c2` para `whsec_novo_7f3a`, e o antigo vale até sexta às 18:00. Na semana passada, o receptor do Tico recusava 18% dos webhooks e aceitou um evento repetido de três dias atrás; depois, a v2 atrasada do ped_4512 desfez a v3, e o evt_9a1 baixou o estoque duas vezes. A Ada propõe: \"Desta vez a gente escreve o receptor inteiro, e a auditoria da Dona Ruth roda contra ele antes das 09:00.\"",
    "Monday, 07:45. Ribeira has warned: today at 09:00 the signing secret changes from `whsec_antigo_19c2` to `whsec_novo_7f3a`, and the old one stays valid until Friday at 18:00. Last week, Tico's receiver rejected 18% of webhooks and accepted a three-day-old replayed event; then ped_4512's delayed v2 undid v3, and evt_9a1 lowered stock twice. Ada suggests: \"This time we write the whole receiver, and Dona Ruth's audit runs against it before 09:00.\""),
  L("O receptor segue uma ordem que não se troca. **1)** Confere a assinatura sobre `t + \".\" + corpoCru`, com cada segredo válido e comparação em tempo constante, e recusa timestamp a mais de 300 s do relógio, para trás ou para frente. **2)** Só então lê o JSON. **3)** Se o id do evento já foi visto, responde 200 sem efeito. **4)** Se a versão não é mais nova que a guardada, registra o id e responde 200 sem efeito. **5)** Grava o estado novo, põe o trabalho lento na fila e responde 200. Deduplicar **antes** de verificar deixaria qualquer um \"queimar\" ids de eventos legítimos com pedidos forjados. Na rotação, o receptor aceita os dois segredos por um prazo combinado; a Ribeira assina cada entrega, inclusive as reentregas, com o segredo dela no momento do envio.",
    "The receiver follows an order that doesn't change. **1)** It checks the signature over `t + \".\" + corpoCru`, with each valid secret and constant-time comparison, and rejects a timestamp more than 300 s from the clock, backwards or forwards. **2)** Only then does it parse the JSON. **3)** If the event id has been seen, it replies 200 with no effect. **4)** If the version isn't newer than the stored one, it records the id and replies 200 with no effect. **5)** It stores the new state, puts the slow work on the queue and replies 200. Deduplicating **before** verifying would let anyone \"burn\" legitimate event ids with forged requests. During rotation, the receiver accepts both secrets for an agreed period; Ribeira signs each delivery, retries included, with whatever secret it holds at the time of sending."),
  [termo(L("Rotação de segredo", "Secret rotation"), L("Troca do segredo de assinatura com um período em que o antigo e o novo valem, para nenhuma entrega cair no meio.", "Changing the signing secret with a period when both old and new are valid, so no delivery falls through the gap.")),
   termo(L("Corpo cru", "Raw body"), L("Os bytes exatos que chegaram (`pedido.corpoCru`), antes de qualquer leitura de JSON; é sobre eles que a assinatura foi feita.", "The exact bytes that arrived (`pedido.corpoCru`), before any JSON parsing; the signature was made over them.")),
   termo(L("Queimar um id", "Burning an id"), L("Gravar como visto um id de evento a partir de um pedido falso, fazendo o evento verdadeiro ser descartado depois como duplicado.", "Recording an event id as seen from a forged request, so the real event is later discarded as a duplicate."))],
  [oficina(L("Escreva a verificação. O cabeçalho é `Ribeira-Assinatura: t=<segundos>,v1=<hex>`. Recalcule `ctx.hmacSha256Hex(segredo, t + \".\" + pedido.corpoCru)` com **cada** segredo de `ctx.dados.segredos` (o novo e o antigo) e compare com `ctx.iguaisTempoConstante`. Recuse com 401: cabeçalho ausente ou torto, `t` a mais de **300 s** de `ctx.agora() / 1000` (passado ou futuro), ou assinatura que não confere. Válido: 200 com `{recebido: true}`.",
            "Write the verification. The header is `Ribeira-Assinatura: t=<seconds>,v1=<hex>`. Recompute `ctx.hmacSha256Hex(secret, t + \".\" + pedido.corpoCru)` with **each** secret in `ctx.dados.segredos` (new and old) and compare using `ctx.iguaisTempoConstante`. Reject with 401: a missing or malformed header, `t` more than **300 s** from `ctx.agora() / 1000` (past or future), or a signature that doesn't match. Valid: 200 with `{recebido: true}`."),
     _M09C_ASSIN_INICIAL,
     [{"nome": L("Assinatura sobre o corpo cru, com os espaços que vieram", "Signature over the raw body, with the spaces it arrived with"), "dados": _D9,
       "passos": [passo(_ribeira(_EVT701), {"status": 200, "campos": {"recebido": True}})]},
      {"nome": L("Corpo ou timestamp alterados: 401", "Body or timestamp altered: 401"), "dados": _D9,
       "passos": [passo({**_ribeira(_EVT701), "corpo": _EVT701.replace("40", "400")}, _OK401),
                  passo(_ribeira(_EVT701, t_assinado=_AGORA_S - 259200), _OK401)]},
      {"nome": L("Rotação: o segredo antigo ainda vale; um desconhecido, não", "Rotation: the old secret still works; an unknown one doesn't"), "dados": _D9,
       "passos": [passo(_ribeira(_EVT701, segredo=_ANTIGO), {"status": 200}),
                  passo(_ribeira(_EVT701, segredo="whsec_vazado_0000"), _OK401)]},
      {"nome": L("Tolerância de 300 s, para trás e para frente", "300 s tolerance, backwards and forwards"), "dados": _D9,
       "passos": [passo(_ribeira(_EVT701, t=_AGORA_S - 301), _OK401),
                  passo(_ribeira(_EVT701, t=_AGORA_S + 301), _OK401),
                  passo(_ribeira(_EVT701, t=_AGORA_S - 299), {"status": 200})]},
      {"nome": L("Cabeçalho ausente ou torto: 401, sem quebrar", "Missing or malformed header: 401, without crashing"), "dados": _D9,
       "passos": [passo(_ribeira(_EVT701, cabecalho=""), _OK401),
                  passo(_ribeira(_EVT701, cabecalho="v1=" + _hmac_hex(_NOVO, f"{_AGORA_S}.{_EVT701}")), _OK401),
                  passo(_ribeira(_EVT701, cabecalho=f"t=agora,v1=abc"), _OK401)]}],
     _M09C_ASSIN_SOLUCAO,
     L("A conta é sobre `t + \".\" + corpoCru`: re-serializar com `JSON.stringify(pedido.corpo)` tira os espaços que a Ribeira mandou, e era daí que vinham os 18% de 401. O timestamp entra na conta, então trocar `t` sem reassinar não funciona, e a tolerância barra a repetição do evento de três dias atrás. `Math.abs` pega também o relógio adiantado. A rotação é uma lista de segredos, e a comparação é em tempo constante. E um cabeçalho torto não pode virar 500: o emissor trataria como falha e reentregaria.",
       "The maths is over `t + \".\" + corpoCru`: re-serialising with `JSON.stringify(pedido.corpo)` strips the spaces Ribeira sent, and that's where the 18% of 401s came from. The timestamp is part of what's signed, so changing `t` without re-signing doesn't work, and the tolerance blocks replay of the three-day-old event. `Math.abs` also catches a clock running ahead. Rotation is a list of secrets, and the comparison is constant-time. And a malformed header must not become a 500: the sender would treat it as a failure and redeliver."),
     [L("Quais bytes a Ribeira assinou: o JSON que você leu ou o texto que chegou?", "Which bytes did Ribeira sign: the JSON you parsed or the text that arrived?"),
      L("`ctx.dados.segredos.some((s) => ctx.iguaisTempoConstante(ctx.hmacSha256Hex(s, t + \".\" + pedido.corpoCru), v1))`, depois de conferir `t` contra `ctx.agora() / 1000`.", "`ctx.dados.segredos.some((s) => ctx.iguaisTempoConstante(ctx.hmacSha256Hex(s, t + \".\" + pedido.corpoCru), v1))`, after checking `t` against `ctx.agora() / 1000`.")],
     contexto=troca(L("Entrega da Ribeira, 09:00:00", "Ribeira delivery, 09:00:00"),
       "POST /webhooks/ribeira\nRibeira-Assinatura: t=" + str(_AGORA_S) + ",v1=" + _hmac_hex(_NOVO, f"{_AGORA_S}.{_EVT701}")[:12] + "…\nContent-Type: application/json\n\n" + _EVT701)),
   escolha(L("Para a rotação, três propostas chegam à Ada. Qual ela aprova?", "Three proposals for the rotation reach Ada. Which does she approve?"),
     [(L("Trocar o segredo na Atlas às 09:00 em ponto, junto com a Ribeira", "Switch the secret at Atlas at 09:00 sharp, together with Ribeira"), False,
       L("Os dois deploys nunca são simultâneos, e reentregas e eventos em trânsito ainda vêm com o segredo antigo: tudo isso vira 401.", "The two deploys are never simultaneous, and retries and in-flight events still carry the old secret: all of that becomes a 401.")),
      (L("Aceitar os dois até sexta 18:00 e então tirar o antigo", "Accept both until Friday 18:00, then remove the old one"), True,
       L("Isso: nenhuma entrega cai no meio, e o antigo tem data para morrer.", "Right: no delivery falls through the gap, and the old one has a date to die.")),
      (L("Aceitar o antigo para sempre, porque reentregas podem chegar dias depois", "Accept the old one forever, because retries can arrive days later"), False,
       L("A Ribeira assina cada reentrega com o segredo da hora; e se o antigo vazou, ele continuaria valendo.", "Ribeira signs each retry with the current secret; and if the old one leaked, it would stay valid."))],
     L("Rotação é uma janela: os dois valem por um prazo combinado, e depois o antigo sai da lista. É também o que permite trocar um segredo vazado sem derrubar a integração.", "Rotation is a window: both are valid for an agreed period, then the old one comes off the list. It's also what lets you replace a leaked secret without breaking the integration."),
     [L("O que acontece com um evento assinado às 08:59:59 que chega às 09:00:01?", "What happens to an event signed at 08:59:59 that arrives at 09:00:01?"),
      L("E se o segredo antigo vazou, quanto tempo ele deve continuar valendo?", "And if the old secret leaked, how long should it stay valid?")]),
   oficina(L("A verificação está pronta em `assinaturaValida`. Escreva o resto de `POST /webhooks/ribeira` para eventos `{id, pedido, versao, status}`. Evento já visto (`ctx.dados.vistos`): 200 sem efeito. Versão **menor ou igual** à guardada em `ctx.dados.pedidos`: registre o id e responda 200 sem efeito. Senão: atualize `ctx.dados.pedidos[pedido]` com `{versao, status}`, ponha o evento em `ctx.dados.fila` (baixa de estoque e aviso vão para o worker) e responda 200. Assinatura inválida: 401 sem gravar **nada**.",
            "Verification is ready in `assinaturaValida`. Write the rest of `POST /webhooks/ribeira` for events `{id, pedido, versao, status}`. An event already seen (`ctx.dados.vistos`): 200 with no effect. A version **lower than or equal to** the one stored in `ctx.dados.pedidos`: record the id and reply 200 with no effect. Otherwise: update `ctx.dados.pedidos[pedido]` with `{versao, status}`, push the event onto `ctx.dados.fila` (stock and notifications go to the worker) and reply 200. Invalid signature: 401 and **nothing** stored."),
     _M09C_DEDUP_INICIAL,
     [{"nome": L("Evento novo: estado atualizado, evento na fila, 200", "New event: state updated, event queued, 200"), "dados": _D9D,
       "passos": [passo(_ribeira(_evt("evt_9a1", 2, "pago")), {"status": 200, "dados": {"pedidos.ped_4512": {"versao": 2, "status": "pago"}, "fila.length": 1}})]},
      {"nome": L("Reentrega do evt_9a1: 200 e nada a mais", "evt_9a1 redelivered: 200 and nothing more"), "dados": _D9D,
       "passos": [passo(_ribeira(_evt("evt_9a1", 2, "pago")), {"status": 200}), passo(_ribeira(_evt("evt_9a1", 2, "pago")), {"status": 200, "dados": {"fila.length": 1}})]},
      {"nome": L("A v2 atrasada não desfaz a v3", "The delayed v2 doesn't undo v3"), "dados": _D9D,
       "passos": [passo(_ribeira(_evt("evt_b03", 3, "enviado")), {"status": 200}),
                  passo(_ribeira(_evt("evt_9a1", 2, "pago")), {"status": 200, "dados": {"pedidos.ped_4512": {"versao": 3, "status": "enviado"}, "fila.length": 1}})]},
      {"nome": L("Mesma versão com outro id: ignorada", "Same version under another id: ignored"), "dados": _D9D,
       "passos": [passo(_ribeira(_evt("evt_9a1", 2, "pago")), {"status": 200}), passo(_ribeira(_evt("evt_9a7", 2, "pago")), {"status": 200, "dados": {"fila.length": 1}})]},
      {"nome": L("Pedido forjado não grava nada, nem o id", "A forged request stores nothing, not even the id"), "dados": _D9D,
       "passos": [passo(_ribeira(_evt("evt_c19", 4, "cancelado"), segredo="whsec_chute"), {"status": 401, "dados": {"vistos": {}, "fila": [], "pedidos.ped_4512.versao": 1}}),
                  passo(_ribeira(_evt("evt_c19", 4, "cancelado")), {"status": 200, "dados": {"fila.length": 1, "pedidos.ped_4512.status": "cancelado"}})]}],
     _M09C_DEDUP_SOLUCAO,
     L("Duas barreiras, nesta ordem: o **id** pega a reentrega do evt_9a1, e a **versão** pega a v2 que chegou depois da v3, mesmo com id diferente. O teste é `<=`: versão igual com outro id é o mesmo estado contado de novo. Nos dois casos a resposta é 200, porque para a Ribeira não há nada a repetir; um 409 faria ela reentregar por dias. Tudo vem **depois** da assinatura: se o id fosse gravado antes, um pedido forjado com `evt_c19` faria o evento verdadeiro ser descartado como duplicado. E o trabalho lento vai para a fila, então a resposta sai em milissegundos, longe dos 10 s de timeout.",
       "Two barriers, in this order: the **id** catches evt_9a1's redelivery, and the **version** catches the v2 that arrived after v3, even under a different id. The test is `<=`: the same version under another id is the same state counted again. In both cases the reply is 200, because for Ribeira there's nothing to retry; a 409 would make it redeliver for days. Everything comes **after** the signature: if the id were recorded first, a forged request with `evt_c19` would get the real event discarded as a duplicate. And the slow work goes on the queue, so the reply goes out in milliseconds, far from the 10 s timeout."),
     [L("Que duas perguntas você faz antes de aplicar um evento, e o que responde quando a resposta é \"já tenho\"?", "Which two questions do you ask before applying an event, and what do you reply when the answer is \"I already have it\"?"),
      L("`if (ctx.dados.vistos[evento.id]) return 200;` → marque o id → `if (atual && evento.versao <= atual.versao) return 200;` → atualize, enfileire, 200.", "`if (ctx.dados.vistos[evento.id]) return 200;` → record the id → `if (atual && evento.versao <= atual.versao) return 200;` → update, enqueue, 200.")])],
  oficina(L("Caso novo: a Estação Norte manda webhooks em outro formato. `Norte-Assinatura-256: sha256=<hex>` é o HMAC-SHA256 só do corpo cru, com `ctx.dados.segredo`, sem timestamp. Cada entrega tem `Norte-Entrega` (um id que se repete nas reentregas) e `Norte-Evento`. Assinatura sem o prefixo ou errada: 401 sem gravar nada. Entrega repetida (`ctx.dados.entregas`): 200 sem efeito. `ping`: 200 sem ir para a fila. Os outros: ponha `{entrega, evento, dados}` em `ctx.dados.fila` e responda 200.",
          "New case: Estação Norte sends webhooks in another format. `Norte-Assinatura-256: sha256=<hex>` is the HMAC-SHA256 of the raw body only, with `ctx.dados.segredo`, no timestamp. Each delivery has `Norte-Entrega` (an id that repeats on redelivery) and `Norte-Evento`. A signature without the prefix or a wrong one: 401 and nothing stored. A repeated delivery (`ctx.dados.entregas`): 200 with no effect. `ping`: 200 without going on the queue. The rest: push `{entrega, evento, dados}` onto `ctx.dados.fila` and reply 200."),
    _M09C_TRANSF_INICIAL,
    [{"nome": L("Entrega assinada: 200 e evento na fila", "Signed delivery: 200 and event queued"), "dados": _D9T,
      "passos": [passo(_norte(_EST, "e-3f1c"), {"status": 200, "dados": {"fila.length": 1, "fila.0.evento": "estoque.baixo", "fila.0.dados.estoque": 14}})]},
     {"nome": L("Sem o prefixo, ou com assinatura errada: 401 e nada gravado", "No prefix, or a wrong signature: 401 and nothing stored"), "dados": _D9T,
      "passos": [passo(_norte(_EST, "e-3f1c", assinatura=_hmac_hex(_SEG_NORTE, _EST)), {"status": 401}),
                 passo(_norte(_EST, "e-3f1c", assinatura="sha256=" + _hmac_hex("whsec_chute", _EST)), {"status": 401, "dados": {"fila": [], "entregas": {}}})]},
     {"nome": L("Reentrega com o mesmo Norte-Entrega: uma vez só", "Redelivery with the same Norte-Entrega: once only"), "dados": _D9T,
      "passos": [passo(_norte(_EST, "e-3f1c"), {"status": 200}), passo(_norte(_EST, "e-3f1c"), {"status": 200, "dados": {"fila.length": 1}}),
                 passo(_norte(_EST, "e-77aa"), {"status": 200, "dados": {"fila.length": 2}})]},
     {"nome": L("Ping: 200 e nada na fila", "Ping: 200 and nothing queued"), "dados": _D9T,
      "passos": [passo(_norte(_PING, "e-0001", evento="ping"), {"status": 200, "dados": {"fila.length": 0}})]}],
    _M09C_TRANSF_SOLUCAO,
    L("Mesmo princípio, outro formato: assinatura primeiro, sobre o corpo cru, em tempo constante, e com o prefixo `sha256=` fazendo parte do valor comparado. Sem timestamp na conta, não há tolerância de tempo para barrar repetição: a defesa contra replay passa a ser a deduplicação por `Norte-Entrega`, então o registro das entregas precisa durar mais que a janela de reentregas da Norte. O `ping` prova que o endpoint está vivo e não gera trabalho.",
      "Same principle, different format: signature first, over the raw body, in constant time, with the `sha256=` prefix part of the compared value. With no timestamp in what's signed, there's no time tolerance to block replay: the defence against replay becomes deduplication by `Norte-Entrega`, so the delivery record must outlast Norte's redelivery window. The `ping` proves the endpoint is alive and creates no work."),
    [L("Sem timestamp, o que impede alguém de repetir uma entrega capturada?", "With no timestamp, what stops someone replaying a captured delivery?"),
     L("`const esperada = \"sha256=\" + ctx.hmacSha256Hex(ctx.dados.segredo, pedido.corpoCru);` e `ctx.iguaisTempoConstante(esperada, recebida)`; depois, `ctx.dados.entregas[entrega]`.", "`const esperada = \"sha256=\" + ctx.hmacSha256Hex(ctx.dados.segredo, pedido.corpoCru);` and `ctx.iguaisTempoConstante(esperada, recebida)`; then `ctx.dados.entregas[entrega]`.")]),
  L("Assinatura sobre o **corpo cru** antes de tudo, com os segredos da rotação; depois **id**, depois **versão**, e 200 rápido com o trabalho na fila.", "Signature over the **raw body** before anything else, with the rotation's secrets; then **id**, then **version**, and a fast 200 with the work queued."),
  [escolha(L("Por que o receptor só grava o id do evento como visto **depois** de conferir a assinatura?", "Why does the receiver only record the event id as seen **after** checking the signature?"),
     [(L("Para não gastar memória com pedidos inválidos", "So as not to waste memory on invalid requests"), False, L("Memória é o de menos; o risco é perder eventos verdadeiros.", "Memory is the least of it; the risk is losing real events.")),
      (L("Senão um pedido forjado queima o id do evento verdadeiro", "Otherwise a forged request burns the real event's id"), True, L("Isso: o verdadeiro chegaria depois e seria descartado como duplicado.", "Right: the real one would arrive later and be discarded as a duplicate.")),
      (L("Porque o id só existe depois de ler o JSON", "Because the id only exists after parsing the JSON"), False, L("Dá para ler o JSON antes; a questão é em quem confiar.", "You could parse the JSON first; the point is whom to trust."))],
     L("Nada do pedido conta antes da assinatura, nem para deduplicar.", "Nothing in the request counts before the signature, not even for deduplication."),
     [L("O que um atacante ganha se conseguir marcar `evt_c19` como visto?", "What does an attacker gain by getting `evt_c19` marked as seen?"), L("O evento verdadeiro chega depois.", "The real event arrives later.")])],
  resumo=L("O receptor de webhooks precisa sobreviver à troca de segredo, a reentregas e a eventos fora de ordem, e agora é a pessoa que o escreve.", "The webhook receiver must survive the secret change, redeliveries and out-of-order events, and now the learner writes it."),
  oficina=True))
