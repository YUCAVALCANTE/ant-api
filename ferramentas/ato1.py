"""Ato 1 · Reconhecer: mundos 1 (Requests), 2 (Contracts) e 3 (Validation)."""
from conteudo import *

M = []

# ======================= Mundo 1 · Requests =======================
M.append(missao("m01a", 1, L("A folha que chega ao portão", "The leaf that reaches the gate"), "ada",
  L("São 07:40 na Colônia Atlas. A Estação Sul mandou um pedaço de folha ao portão: um pedido de 12 sementes. O portão respondeu, mas a estação não sabe se o pedido foi criado, e já pensa em mandar de novo. Antes de mexer em qualquer coisa, vamos ler a folha inteira: o que ela pede, a quem, e o que voltou.",
    "It's 07:40 in the Atlas Colony. South Station sent a piece of leaf to the gate: an order for 12 seeds. The gate answered, but the station isn't sure the order was created and is already thinking of sending it again. Before touching anything, let's read the whole leaf: what it asks for, of whom, and what came back."),
  L("Um **pedido HTTP** tem três partes: a **linha de pedido** (método, rota e versão, como `POST /pedidos HTTP/1.1`), os **cabeçalhos** (metadados como `Host` e `Content-Type`) e, às vezes, um **corpo**. A **resposta** tem a linha de status (`HTTP/1.1 201 Created`), cabeçalhos e corpo. O **método** tem semântica definida pela RFC 9110: um método **seguro** (GET, HEAD, OPTIONS e o raro TRACE) não muda nada no servidor; um método **idempotente** (os seguros mais PUT e DELETE) pode ser repetido sem mudar o resultado final. O **status** diz, pela primeira casa, quem resolveu ou quem errou: 2xx sucesso, 3xx vá a outro lugar, 4xx o pedido tem problema, 5xx o servidor falhou.",
    "An **HTTP request** has three parts: the **request line** (method, path and version, like `POST /pedidos HTTP/1.1`), the **headers** (metadata such as `Host` and `Content-Type`) and, sometimes, a **body**. The **response** has a status line (`HTTP/1.1 201 Created`), headers and a body. The **method** has semantics defined by RFC 9110: a **safe** method (GET, HEAD, OPTIONS and the rarely used TRACE) changes nothing on the server; an **idempotent** method (the safe ones plus PUT and DELETE) can be repeated without changing the end result. The **status** tells you, by its first digit, who succeeded or who got it wrong: 2xx success, 3xx look elsewhere, 4xx the request has a problem, 5xx the server failed."),
  [termo(L("Linha de pedido", "Request line"), L("A primeira linha do pedido: método, rota e versão do protocolo.", "The first line of a request: method, path and protocol version.")),
   termo(L("Método seguro", "Safe method"), L("Só lê. O cliente não pede nenhuma mudança de estado no servidor (GET, HEAD, OPTIONS e o raro TRACE).", "Read-only. The client asks for no change of state on the server (GET, HEAD, OPTIONS and the rarely used TRACE).")),
   termo(L("Idempotente", "Idempotent"), L("Repetir o mesmo pedido deixa o servidor no mesmo estado que mandá-lo uma vez.", "Sending the same request again leaves the server in the same state as sending it once.")),
   termo(L("Código de status", "Status code"), L("Número de três dígitos na resposta; a primeira casa diz a família.", "Three-digit number in the response; the first digit gives the family."))],
  [escolha(L("Olhe a folha que a Estação Sul mandou. Onde o portão descobre **o que** a estação quer fazer e **com qual recurso**?", "Look at the leaf South Station sent. Where does the gate find out **what** the station wants to do and **to which resource**?"),
     [(L("Na linha de pedido: POST /pedidos", "In the request line: POST /pedidos"), True, L("Isso. O método diz a ação (criar algo numa coleção) e a rota diz o recurso (a coleção de pedidos).", "Right. The method gives the action (create something in a collection) and the path gives the resource (the orders collection).")),
      (L("No cabeçalho Host: portao.atlas", "In the Host header: portao.atlas"), False, L("O Host diz para qual servidor a folha vai, não o que fazer lá dentro.", "Host says which server the leaf is for, not what to do once there.")),
      (L("No corpo: o JSON com os campos item e qtd", "In the body: the JSON with item and qtd"), False, L("O corpo traz os dados do novo pedido, mas sozinho não diz se é criar, trocar ou apagar.", "The body carries the new order's data, but on its own it doesn't say whether to create, replace or delete."))],
     L("A **linha de pedido** concentra a intenção: método (POST) mais rota (/pedidos). Cabeçalhos descrevem o pedido e o corpo carrega os dados.", "The **request line** holds the intent: method (POST) plus path (/pedidos). Headers describe the request and the body carries the data."),
     [L("Qual parte combina um verbo com um endereço?", "Which part pairs a verb with an address?"), L("É a primeira linha, antes de qualquer cabeçalho.", "It's the very first line, before any header.")],
     contexto=troca(L("Folha da Estação Sul", "South Station's leaf"), 'POST /pedidos HTTP/1.1\nHost: portao.atlas\nContent-Type: application/json\nContent-Length: 30\n\n{"item":"semente","qtd":12}')),
   classificar(L("Agora a troca completa. Separe cada linha na parte a que ela pertence.", "Now the full exchange. Sort each line into the part it belongs to."),
     [("lp", L("Linha de pedido", "Request line")), ("ls", L("Linha de status", "Status line")), ("cab", L("Cabeçalho", "Header")), ("corpo", L("Corpo", "Body"))],
     [(L("POST /pedidos HTTP/1.1", "POST /pedidos HTTP/1.1"), "lp"),
      (L("HTTP/1.1 201 Created", "HTTP/1.1 201 Created"), "ls"),
      (L("Content-Type: application/json", "Content-Type: application/json"), "cab"),
      (L("Location: /pedidos/4512", "Location: /pedidos/4512"), "cab"),
      (L('{"id":"4512","status":"recebido"}', '{"id":"4512","status":"recebido"}'), "corpo")],
     L("Pedido e resposta têm a mesma forma: uma primeira linha, cabeçalhos no formato `Nome: valor`, uma linha em branco e o corpo. O `Location` é cabeçalho da resposta: diz onde o recurso novo mora.", "Request and response share the same shape: a first line, headers in `Name: value` form, a blank line and the body. `Location` is a response header: it says where the new resource lives."),
     [L("Cabeçalhos sempre têm dois-pontos depois do nome.", "Headers always have a colon after the name."), L("A linha que começa com HTTP/1.1 e um número é a de status.", "The line starting with HTTP/1.1 and a number is the status line.")]),
   classificar(L("O Tico quer saber o que o portão pode repetir sem medo. Classifique cada método pela RFC 9110.", "Tico wants to know what the gate can repeat without fear. Classify each method according to RFC 9110."),
     [("seg", L("Seguro (e idempotente)", "Safe (and idempotent)")), ("idem", L("Idempotente, não seguro", "Idempotent, not safe")), ("nada", L("Nenhum dos dois garantido", "Neither guaranteed"))],
     [(L("GET", "GET"), "seg"), (L("HEAD", "HEAD"), "seg"), (L("OPTIONS", "OPTIONS"), "seg"),
      (L("PUT", "PUT"), "idem"), (L("DELETE", "DELETE"), "idem"),
      (L("POST", "POST"), "nada"), (L("PATCH", "PATCH"), "nada")],
     L("Todo método seguro é idempotente, mas não o contrário. PUT troca o recurso inteiro por uma representação: mandar duas vezes dá o mesmo estado. DELETE também: a segunda vez pode responder 404, mas o recurso continua apagado. POST não tem essa garantia, e PATCH só é idempotente se o formato do patch for (um patch que diz \"some 1\" não é).", "Every safe method is idempotent, but not the other way round. PUT replaces the whole resource with a representation: sending it twice gives the same state. So does DELETE: the second call may return 404, but the resource stays deleted. POST has no such guarantee, and PATCH is only idempotent if the patch format is (a patch saying \"add 1\" isn't)."),
     [L("Idempotente fala do estado final, não da resposta igual.", "Idempotent is about the final state, not an identical response."), L("PUT manda o recurso inteiro; POST pede para criar mais um.", "PUT sends the whole resource; POST asks to create one more.")]),
   escolha(L("O Tico pôs nos e-mails de confirmação um link `GET /pedidos/4512/cancelar`. Na segunda de manhã, 300 pedidos amanheceram cancelados: o antivírus do provedor de e-mail abre todos os links para inspecionar. Qual é a correção certa?", "Tico put a `GET /pedidos/4512/cancelar` link in confirmation e-mails. On Monday morning, 300 orders had been cancelled overnight: the mail provider's virus scanner opens every link to inspect it. What is the right fix?"),
     [(L("Manter o GET, mas exigir que a pessoa esteja logada", "Keep the GET, but require the person to be logged in"), False, L("O scanner pode estar usando a sessão de quem abriu o e-mail, e navegadores também pré-carregam links. O problema é o método: GET promete não mudar nada.", "The scanner may be riding on the reader's session, and browsers also prefetch links. The problem is the method: GET promises to change nothing.")),
      (L("O link abre uma página, e cancelar é um POST", "The link opens a page, and cancelling is a POST"), True, L("Isso. GET é seguro pela RFC 9110: robôs, caches e pré-carregamento podem chamá-lo à vontade. Mudança de estado vai num método não seguro, disparado por uma ação explícita.", "Right. GET is safe under RFC 9110: bots, caches and prefetchers may call it freely. A change of state belongs in an unsafe method, triggered by an explicit action.")),
      (L("Manter o GET e pedir ?confirmar=sim na URL", "Keep the GET and require ?confirmar=sim in the URL"), False, L("O scanner abre a URL do jeito que está no e-mail, com o parâmetro junto. Continua sendo um GET com efeito colateral.", "The scanner opens the URL exactly as it appears in the e-mail, parameter included. It's still a GET with a side effect."))],
     L("**GET com efeito colateral é erro de projeto.** Quem chama GET (scanners, crawlers, pré-carregamento, caches) tem o direito de supor que nada muda. Cancelar é POST (ou PATCH/DELETE), depois de uma ação explícita da pessoa.", "**A GET with a side effect is a design error.** Anything that calls GET (scanners, crawlers, prefetchers, caches) is entitled to assume nothing changes. Cancelling is a POST (or PATCH/DELETE), after an explicit action by the person."),
     [L("Que promessa o método GET faz a quem o chama?", "What promise does GET make to its callers?"), L("Se é seguro, qualquer robô pode chamar. Então a ação precisa de outro método.", "If it's safe, any bot may call it. So the action needs another method.")]),
   multipla(L("A conexão caiu depois que a estação enviou a folha, e ela não sabe se o portão recebeu. Quais pedidos a biblioteca do cliente pode **repetir sozinha** sem risco de efeito duplicado?", "The connection dropped after the station sent the leaf, and it doesn't know whether the gate received it. Which requests can the client library **repeat on its own** with no risk of a duplicate effect?"),
     [(L("GET /estoque/semente", "GET /estoque/semente"), True),
      (L("PUT /pedidos/4512 com o pedido inteiro", "PUT /pedidos/4512 with the whole order"), True),
      (L("DELETE /pedidos/4512", "DELETE /pedidos/4512"), True),
      (L("POST /pedidos com 12 sementes", "POST /pedidos with 12 seeds"), False),
      (L('PATCH /estoque/semente com {"somar": 5}', 'PATCH /estoque/semente with {"somar": 5}'), False)],
     L("GET, PUT e DELETE são idempotentes: repetir leva ao mesmo estado. POST pode criar um segundo pedido, e um PATCH que soma 5 soma 10 se chegar duas vezes. É por isso que clientes HTTP sérios só repetem sozinhos métodos idempotentes (POST seguro exige uma chave de idempotência, assunto do mundo 4).", "GET, PUT and DELETE are idempotent: repeating them reaches the same state. POST may create a second order, and a PATCH that adds 5 adds 10 if it arrives twice. That is why serious HTTP clients only auto-retry idempotent methods (safe POST retries need an idempotency key, a topic for world 4)."),
     [L("Para cada um, pergunte: se chegar duas vezes, o estado muda duas vezes?", "For each one, ask: if it arrives twice, does the state change twice?"), L("Trocar por um valor fixo é idempotente; somar não é.", "Setting a fixed value is idempotent; adding isn't.")]),
   classificar(L("O painel do portão mostra os status da última hora. Ponha cada um na sua família.", "The gate dashboard shows the last hour's status codes. Put each one in its family."),
     [("2", L("2xx · deu certo", "2xx · it worked")), ("3", L("3xx · vá a outro lugar", "3xx · look elsewhere")), ("4", L("4xx · o pedido tem problema", "4xx · the request has a problem")), ("5", L("5xx · o servidor falhou", "5xx · the server failed"))],
     [(L("201 Created", "201 Created"), "2"), (L("204 No Content", "204 No Content"), "2"),
      (L("304 Not Modified", "304 Not Modified"), "3"), (L("308 Permanent Redirect", "308 Permanent Redirect"), "3"),
      (L("404 Not Found", "404 Not Found"), "4"), (L("422 Unprocessable Content", "422 Unprocessable Content"), "4"),
      (L("503 Service Unavailable", "503 Service Unavailable"), "5")],
     L("A primeira casa já orienta a reação: 4xx pede que o **cliente** mude o pedido (repetir igual não adianta); 5xx diz que o **servidor** falhou, e às vezes vale tentar de novo mais tarde. O 304 é da família 3xx: \"use a cópia que você já tem\".", "The first digit already guides the reaction: 4xx asks the **client** to change the request (repeating it unchanged won't help); 5xx says the **server** failed, and sometimes it's worth trying again later. 304 belongs to 3xx: \"use the copy you already have\"."),
     [L("Só a primeira casa importa para a família.", "Only the first digit matters for the family."), L("304 manda o cliente usar outra coisa: a cópia dele.", "304 sends the client to something else: its own copy.")]),
   bancada(L("Monte a folha que cria o pedido de 12 sementes da Estação Sul. Meta: 201 Created com Location.", "Build the leaf that creates South Station's order for 12 seeds. Goal: 201 Created with Location."),
     [("metodo", L("Método", "Method"), [("GET", L("GET", "GET")), ("POST", L("POST", "POST")), ("PUT", L("PUT", "PUT"))]),
      ("rota", L("Rota", "Path"), [("colecao", L("/pedidos", "/pedidos")), ("item", L("/pedidos/4512", "/pedidos/4512"))]),
      ("tipo", L("Content-Type", "Content-Type"), [("json", L("application/json", "application/json")), ("texto", L("text/plain", "text/plain"))])],
     {"metodo": "GET", "rota": "colecao", "tipo": "texto"},
     [teste(L("Criar o pedido", "Create the order"), 'METODO ROTA HTTP/1.1\nHost: portao.atlas\nContent-Type: TIPO\n\n{"item":"semente","qtd":12}',
        [caso({"metodo": "GET", "rota": "colecao"}, L("200 OK · lista com 37 pedidos de ontem (nenhum pedido novo foi criado: GET só lê)", "200 OK · list of 37 orders from yesterday (no new order was created: GET only reads)"), False),
         caso({"metodo": "GET", "rota": "item"}, L("404 Not Found · o pedido 4512 ainda não existe", "404 Not Found · order 4512 doesn't exist yet"), False),
         caso({"metodo": "PUT", "rota": "colecao"}, "405 Method Not Allowed\nAllow: GET, POST", False),
         caso({"metodo": "POST", "rota": "item"}, "405 Method Not Allowed\nAllow: GET, PUT, DELETE", False),
         caso({"metodo": "PUT", "rota": "item", "tipo": "texto"}, L("415 Unsupported Media Type · o portão só lê corpo em application/json", "415 Unsupported Media Type · the gate only reads application/json bodies"), False),
         caso({"metodo": "PUT", "rota": "item"}, L("201 Created · pedido criado em /pedidos/4512, mas o id foi escolhido pelo cliente e outra estação já ia usar 4512", "201 Created · order created at /pedidos/4512, but the client chose the id and another station was about to use 4512"), False),
         caso({"tipo": "texto"}, L("415 Unsupported Media Type · o portão só lê corpo em application/json", "415 Unsupported Media Type · the gate only reads application/json bodies"), False),
         caso({}, "201 Created\nLocation: /pedidos/4512\nContent-Type: application/json\n\n{\"id\":\"4512\",\"status\":\"recebido\"}", True)])],
     {"metodo": "POST", "rota": "colecao", "tipo": "json"},
     L("Criar um item numa coleção, deixando o servidor escolher o id, é **POST na coleção** (`POST /pedidos`). O corpo é JSON, então o `Content-Type` tem que dizer `application/json`, senão o portão responde 415. O servidor devolve **201** com `Location` apontando o recurso novo. PUT num item cria só quando o cliente pode escolher o id, e aqui quem numera é a colônia.", "Creating an item in a collection, letting the server choose the id, is **POST to the collection** (`POST /pedidos`). The body is JSON, so `Content-Type` must say `application/json`, or the gate replies 415. The server returns **201** with `Location` pointing at the new resource. PUT to an item only creates when the client may choose the id, and here the colony does the numbering."),
     [L("Quem escolhe o número do pedido novo: a estação ou a colônia?", "Who picks the new order's number: the station or the colony?"), L("Se a colônia numera, o pedido vai para a coleção, não para um item. E o corpo é JSON.", "If the colony numbers it, the request goes to the collection, not an item. And the body is JSON.")],
     modo="cliente")],
  escolha(L("A Estação Norte quer saber se o catálogo de 4 MB mudou e qual é o tamanho dele, sem baixar o corpo. Qual método ela deve usar?", "North Station wants to know whether the 4 MB catalogue has changed and how big it is, without downloading the body. Which method should it use?"),
     [(L("OPTIONS /catalogo", "OPTIONS /catalogo"), False, L("OPTIONS descreve o que o recurso aceita (métodos, CORS), não os metadados do conteúdo.", "OPTIONS describes what the resource supports (methods, CORS), not the content's metadata.")),
      (L("GET /catalogo?corpo=nao", "GET /catalogo?corpo=nao"), False, L("Esse parâmetro não existe no HTTP; o servidor mandaria os 4 MB ou trataria como outra rota.", "That parameter doesn't exist in HTTP; the server would send the 4 MB or treat it as another route.")),
      (L("HEAD /catalogo", "HEAD /catalogo"), True, L("Isso. HEAD devolve os mesmos cabeçalhos do GET (Content-Length, ETag, Last-Modified) sem o corpo.", "Right. HEAD returns the same headers as GET (Content-Length, ETag, Last-Modified) without the body."))],
     L("**HEAD** é um GET sem corpo na resposta: seguro, idempotente e feito para perguntar sobre metadados como `Content-Length` e `ETag`.", "**HEAD** is a GET with no response body: safe, idempotent and made for asking about metadata such as `Content-Length` and `ETag`."),
     [L("Existe um método que é igual ao GET, mas sem corpo na resposta?", "Is there a method that's just like GET, but with no response body?"), L("Ele devolve só a linha de status e os cabeçalhos.", "It returns only the status line and headers.")]),
  L("Leia a linha de pedido primeiro: o **método** promete um efeito (seguro, idempotente ou nenhum dos dois) e o **status** diz quem precisa agir.", "Read the request line first: the **method** promises an effect (safe, idempotent or neither) and the **status** says who needs to act."),
  [escolha(L("Um DELETE /pedidos/4512 deu timeout e o cliente repetiu. A segunda resposta foi 404. O DELETE deixou de ser idempotente?", "A DELETE /pedidos/4512 timed out and the client repeated it. The second response was 404. Has DELETE stopped being idempotent?"),
     [(L("Sim, porque a resposta mudou", "Yes, because the response changed"), False, L("Idempotência fala do estado do servidor, não de respostas iguais.", "Idempotency is about server state, not identical responses.")),
      (L("Não, o estado final é o mesmo", "No, the final state is the same"), True, L("Isso: o pedido continua apagado, uma ou duas chamadas.", "Right: the order stays deleted, after one call or two.")),
      (L("Só se o servidor devolvesse 204", "Only if the server returned 204"), False, L("O código da segunda resposta não muda o estado.", "The second response's code doesn't change the state."))],
     L("Idempotente = mesmo estado final. A resposta pode variar.", "Idempotent = same final state. The response may differ."),
     [L("Depois das duas chamadas, o pedido existe?", "After both calls, does the order exist?"), L("Compare o estado, não a resposta.", "Compare the state, not the response.")])],
  resumo=L("A estação não sabe se o pedido foi criado e precisa ler a troca HTTP inteira.", "The station doesn't know whether its order was created and needs to read the whole HTTP exchange.")))

M.append(missao("m01b", 1, L("Status que dizem a verdade", "Status codes that tell the truth"), "tico",
  L("O Tico está orgulhoso: o painel do portão marca 0% de erro há uma semana. Mas três estações reclamaram hoje às 10:15. O motivo aparece no log: o portão responde **200 OK** para tudo e põe o problema no corpo, como `{\"ok\": false, \"erro\": \"estoque fora do ar\"}`. O monitoramento, os caches e as bibliotecas dos clientes acreditam no 200.",
    "Tico is proud: the gate dashboard has shown 0% errors for a week. But three stations complained today at 10:15. The reason is in the log: the gate answers **200 OK** to everything and puts the problem in the body, like `{\"ok\": false, \"erro\": \"estoque fora do ar\"}`. Monitoring, caches and client libraries all believe the 200."),
  L("O status é o primeiro contrato da resposta, e muita coisa decide só por ele: caches, proxies, novas tentativas automáticas, alertas. Cada código tem **cabeçalhos que o acompanham**: 201 leva `Location`, 405 **precisa** de `Allow`, 401 leva `WWW-Authenticate`, 429 e 503 podem levar `Retry-After`. **Content-Type** descreve o corpo da própria mensagem: no pedido, o que o cliente mandou (se o servidor não aceita, 415); na resposta, o que o servidor devolveu. **Accept** diz o que o cliente **quer receber** (se o servidor não tem, 406). Nos 5xx, a diferença importa: 500 é falha do próprio servidor, 502 e 504 são de um **intermediário** que não recebeu resposta válida (502) ou a tempo (504) do serviço de trás, e 503 é indisponibilidade temporária.",
    "The status is the response's first contract, and plenty of things decide on it alone: caches, proxies, automatic retries, alerts. Each code has **headers that go with it**: 201 carries `Location`, 405 **must** carry `Allow`, 401 carries `WWW-Authenticate`, 429 and 503 may carry `Retry-After`. **Content-Type** describes the body of the message it's on: in a request, what the client sent (if the server won't accept it, 415); in a response, what the server returned. **Accept** says what the client **wants back** (if the server can't provide it, 406). Among the 5xx, the difference matters: 500 is the server's own failure, 502 and 504 come from an **intermediary** that got no valid response (502) or none in time (504) from the service behind it, and 503 is temporary unavailability."),
  [termo(L("Content-Type", "Content-Type"), L("Formato do corpo que vai junto com esta mensagem.", "Format of the body sent with this message.")),
   termo(L("Accept", "Accept"), L("Formatos que o cliente aceita receber na resposta.", "Formats the client is willing to receive in the response.")),
   termo(L("Retry-After", "Retry-After"), L("Quanto esperar antes de tentar de novo: segundos ou uma data HTTP.", "How long to wait before trying again: seconds or an HTTP date.")),
   termo(L("Gateway", "Gateway"), L("Intermediário que repassa o pedido a outro serviço, como o portão da colônia.", "Intermediary that forwards the request to another service, like the colony's gate."))],
  [escolha(L("Por que o `200 OK` com `{\"ok\": false}` no corpo é um problema de verdade, e não só de estilo?", "Why is `200 OK` with `{\"ok\": false}` in the body a real problem, not just a matter of style?"),
     [(L("Porque o JSON fica maior que o necessário", "Because the JSON ends up larger than needed"), False, L("O tamanho é irrelevante. O problema é que tudo que lê status acredita que deu certo.", "Size is irrelevant. The problem is that everything reading the status believes it worked.")),
      (L("Caches e alertas leem o status e acham que deu certo", "Caches and alerts read the status and think it worked"), True, L("Isso. Um cache pode até guardar a resposta de erro como se fosse válida, e o alerta nunca dispara.", "Right. A cache may even store the error response as if it were valid, and the alert never fires.")),
      (L("Porque o HTTP proíbe corpo em qualquer resposta com status 200", "Because HTTP forbids a body in any response with status 200"), False, L("200 normalmente tem corpo. Quem não tem corpo é o 204.", "200 normally has a body. 204 is the one with no body."))],
     L("Status é informação para máquinas que **não leem o seu corpo**: o cache (uma resposta 200 a um GET pode ser guardada), o balanceador, a biblioteca que repete em 503, o painel de taxa de erro. Mentir no status quebra todos eles de uma vez.", "Status is information for machines that **don't read your body**: the cache (a 200 to a GET may be stored), the load balancer, the library that retries on 503, the error-rate dashboard. Lying in the status breaks all of them at once."),
     [L("Quem, além da pessoa que lê o JSON, olha para o status?", "Who, besides the person reading the JSON, looks at the status?"), L("Pense no painel que marcou 0% de erro.", "Think about the dashboard showing 0% errors.")]),
   classificar(L("Casos da manhã no portão. Escolha o status preciso para cada um.", "This morning's cases at the gate. Pick the precise status for each."),
     [("401", L("401 Unauthorized", "401 Unauthorized")), ("403", L("403 Forbidden", "403 Forbidden")), ("404", L("404 Not Found", "404 Not Found")), ("409", L("409 Conflict", "409 Conflict")), ("422", L("422 Unprocessable Content", "422 Unprocessable Content")), ("429", L("429 Too Many Requests", "429 Too Many Requests"))],
     [(L("Folha sem cabeçalho Authorization", "Leaf with no Authorization header"), "401"),
      (L("Token válido da Estação Sul tentando ler o relatório financeiro da colônia", "Valid South Station token trying to read the colony's financial report"), "403"),
      (L("GET /pedidos/9999, que nunca existiu", "GET /pedidos/9999, which never existed"), "404"),
      (L("Cadastrar o apelido \"sul\", que outra estação já usa", "Registering the nickname \"sul\", which another station already uses"), "409"),
      (L('JSON bem formado, mas com "qtd": -3', 'Well-formed JSON, but with "qtd": -3'), "422"),
      (L("A Estação Leste passou de 600 pedidos por minuto", "East Station went over 600 requests per minute"), "429")],
     L("**401** quer dizer \"não sei quem você é\" (credencial ausente ou inválida, com `WWW-Authenticate`); **403**, \"sei quem você é, e não pode\". **409** é conflito com o estado atual do recurso. **422** é conteúdo que se entende mas não passa nas regras. **429** (RFC 6585) é limite de taxa, de preferência com `Retry-After`.", "**401** means \"I don't know who you are\" (missing or invalid credential, with `WWW-Authenticate`); **403** means \"I know who you are, and you can't\". **409** is a conflict with the resource's current state. **422** is content that is understood but breaks the rules. **429** (RFC 6585) is rate limiting, ideally with `Retry-After`."),
     [L("Separe primeiro \"quem é você\" de \"você pode\".", "First separate \"who are you\" from \"are you allowed\"."), L("Apelido repetido briga com algo que já existe; qtd negativa só quebra uma regra.", "A duplicate nickname clashes with something that exists; a negative qty just breaks a rule.")]),
   classificar(L("Agora os erros do lado do servidor. O portão fica na frente do estoque. Qual 5xx cada situação merece?", "Now the server-side errors. The gate sits in front of the stock service. Which 5xx does each situation deserve?"),
     [("500", L("500 Internal Server Error", "500 Internal Server Error")), ("502", L("502 Bad Gateway", "502 Bad Gateway")), ("503", L("503 Service Unavailable", "503 Service Unavailable")), ("504", L("504 Gateway Timeout", "504 Gateway Timeout"))],
     [(L("Exceção não tratada no código do próprio portão", "Unhandled exception in the gate's own code"), "500"),
      (L("O estoque respondeu com HTML de erro truncado no lugar do HTTP esperado", "The stock service answered with truncated error HTML instead of the expected HTTP"), "502"),
      (L("Estoque em manutenção programada até 11:00", "Stock service in planned maintenance until 11:00"), "503"),
      (L("O portão esperou 30 s pelo estoque e desistiu", "The gate waited 30 s for the stock service and gave up"), "504")],
     L("500 aponta para o próprio servidor. 502 e 504 contam que o problema está **atrás** do intermediário: resposta inválida (502) ou nenhuma resposta a tempo (504). 503 diz \"agora não, volte depois\" e pode trazer `Retry-After`. Essa distinção economiza horas num incidente: diz em qual serviço procurar.", "500 points at the server itself. 502 and 504 say the problem is **behind** the intermediary: an invalid response (502) or no response in time (504). 503 says \"not now, come back later\" and may carry `Retry-After`. This distinction saves hours in an incident: it tells you which service to look at."),
     [L("Em quais casos o portão é só o mensageiro?", "In which cases is the gate just the messenger?"), L("Resposta ruim e resposta nenhuma são códigos diferentes.", "A bad response and no response are different codes.")]),
   escolha(L("A rota `/v1/pedidos` vai mudar de vez para `/pedidos`. As estações antigas fazem POST na rota velha. Qual redirecionamento o portão deve devolver?", "The `/v1/pedidos` route is moving for good to `/pedidos`. Older stations POST to the old route. Which redirect should the gate return?"),
     [(L("308 Permanent Redirect", "308 Permanent Redirect"), True, L("Isso. O 308 é permanente e proíbe o cliente de trocar o método: o POST continua POST, com o corpo.", "Right. 308 is permanent and forbids the client from changing the method: the POST stays a POST, with its body.")),
      (L("301 Moved Permanently", "301 Moved Permanently"), False, L("A RFC 9110 permite, por motivo histórico, que o cliente transforme o POST em GET ao seguir um 301. O pedido chegaria sem corpo.", "For historical reasons, RFC 9110 lets a client turn the POST into a GET when following a 301. The order would arrive without its body.")),
      (L("307 Temporary Redirect", "307 Temporary Redirect"), False, L("307 preserva o método, mas diz que a mudança é temporária: o cliente continua usando a rota velha.", "307 preserves the method, but says the move is temporary: the client keeps using the old route."))],
     L("Dois eixos: **permanente ou temporário** e **preserva o método ou não**. 301/302 podem virar GET em clientes antigos; 307/308 garantem o mesmo método e corpo. Mudança definitiva de uma rota com POST: **308**. Mesmo com 308, trate o redirect como ponte temporária: muitos clientes de servidor não seguem redirect em POST e descartam o Authorization ao mudar de host. Avise e meça quem ainda usa a rota velha.", "Two axes: **permanent or temporary**, and **preserves the method or not**. 301/302 may become a GET in older clients; 307/308 guarantee the same method and body. A permanent move for a route that takes POST: **308**. Even with 308, treat the redirect as a temporary bridge: many server-side clients don't follow redirects on POST and drop Authorization when the host changes. Announce it and measure who still uses the old route."),
     [L("O que acontece com o corpo se o POST virar GET?", "What happens to the body if the POST becomes a GET?"), L("Procure o código que é permanente e preserva o método.", "Look for the code that is permanent and preserves the method.")]),
   numero(L("A Estação Leste recebeu esta resposta. Quantos segundos ela deve esperar, no mínimo, antes de mandar o próximo pedido?", "East Station received this response. How many seconds should it wait, at least, before sending the next request?"),
     75, L("`Retry-After` aceita segundos **ou uma data HTTP**. Aqui é uma data: 14:01:20 menos o `Date` da resposta, 14:00:05, dá **75 s**. Use o `Date` do servidor, não o relógio do cliente, que pode estar adiantado ou atrasado.", "`Retry-After` accepts seconds **or an HTTP date**. Here it's a date: 14:01:20 minus the response's `Date`, 14:00:05, gives **75 s**. Use the server's `Date`, not the client's clock, which may be fast or slow."),
     [L("O Retry-After aqui é uma hora, não um número de segundos. Compare com qual outro cabeçalho?", "Retry-After here is a time, not a number of seconds. Compare it with which other header?"), L("De 14:00:05 a 14:01:00 são 55 s; falta somar até 14:01:20.", "From 14:00:05 to 14:01:00 is 55 s; then add up to 14:01:20.")],
     contexto=troca(L("Resposta do portão", "The gate's response"), 'HTTP/1.1 429 Too Many Requests\nDate: Tue, 15 Dec 2026 14:00:05 GMT\nRetry-After: Tue, 15 Dec 2026 14:01:20 GMT\nContent-Type: application/problem+json\n\n{"title":"Limite de 600 pedidos por minuto","status":429}'),
     unidade="s", tolerancia=0.5, dica_erro=L("Subtraia o Date do Retry-After, contando os segundos.", "Subtract Date from Retry-After, counting the seconds.")),
   bancada(L("A Estação Sul precisa enviar um pedido de 40 folhas e receber a confirmação em JSON. Monte os cabeçalhos certos.", "South Station needs to send an order for 40 leaves and get the confirmation back as JSON. Set the right headers."),
     [("auth", L("Authorization", "Authorization"), [("nenhum", L("(sem o cabeçalho)", "(no header)")), ("bearer", L("Bearer tk_sul_4f9a", "Bearer tk_sul_4f9a"))]),
      ("ctype", L("Content-Type", "Content-Type"), [("form", L("application/x-www-form-urlencoded", "application/x-www-form-urlencoded")), ("json", L("application/json", "application/json")), ("xml", L("application/xml", "application/xml"))]),
      ("accept", L("Accept", "Accept"), [("xml", L("application/xml", "application/xml")), ("json", L("application/json", "application/json")), ("html", L("text/html", "text/html"))])],
     {"auth": "nenhum", "ctype": "form", "accept": "xml"},
     [teste(L("Enviar o pedido de 40 folhas", "Send the order for 40 leaves"), 'POST /pedidos HTTP/1.1\nHost: portao.atlas\nAuthorization: ...\nContent-Type: ...\nAccept: ...\n\n{"item":"folha","qtd":40}',
        [caso({"auth": "nenhum"}, "401 Unauthorized\nWWW-Authenticate: Bearer realm=\"atlas\"", False),
         caso({"ctype": ["form", "xml"]}, L("415 Unsupported Media Type · o portão só lê corpo em application/json, e o corpo enviado é JSON com o rótulo errado", "415 Unsupported Media Type · the gate only reads application/json bodies, and the body sent is JSON with the wrong label"), False),
         caso({"accept": ["xml", "html"]}, L("406 Not Acceptable · o portão só sabe responder application/json (o pedido não foi criado)", "406 Not Acceptable · the gate can only answer in application/json (the order was not created)"), False),
         caso({}, "201 Created\nLocation: /pedidos/4530\nContent-Type: application/json\n\n{\"id\":\"4530\",\"item\":\"folha\",\"qtd\":40}", True)])],
     {"auth": "bearer", "ctype": "json", "accept": "json"},
     L("Cada cabeçalho responde a uma pergunta diferente. Sem `Authorization`, **401** com `WWW-Authenticate` dizendo como se autenticar. `Content-Type` rotula o corpo que **vai**: rótulo errado dá **415**. `Accept` diz o que o cliente quer **de volta**: se o servidor não tem esse formato, **406**. Confundir os dois é um dos erros mais comuns em integração.", "Each header answers a different question. Without `Authorization`, **401** with `WWW-Authenticate` saying how to authenticate. `Content-Type` labels the body **going out**: a wrong label gives **415**. `Accept` says what the client wants **back**: if the server doesn't offer that format, **406**. Mixing the two up is one of the most common integration mistakes."),
     [L("Leia cada resposta de erro: ela fala do corpo enviado ou do formato pedido de volta?", "Read each error response: is it about the body sent or the format requested back?"), L("415 fala do Content-Type; 406 fala do Accept.", "415 is about Content-Type; 406 is about Accept.")],
     modo="cliente"),
   bancada(L("Agora do lado do portão: ajuste as respostas para que cada teste receba o status preciso.", "Now on the gate's side: set up the responses so each test gets the precise status."),
     [("criar", L("Ao criar um pedido", "When creating an order"), [("200", L("200 OK com o pedido no corpo", "200 OK with the order in the body")), ("201", L("201 Created com Location", "201 Created with Location")), ("204", L("204 No Content", "204 No Content"))]),
      ("metodo", L("Método que a rota não aceita", "Method the route doesn't accept"), [("404", L("404 Not Found", "404 Not Found")), ("405s", L("405 sem cabeçalho extra", "405 with no extra header")), ("405a", L("405 com Allow", "405 with Allow"))]),
      ("fora", L("Estoque em manutenção", "Stock service under maintenance"), [("200", L("200 com {\"erro\": ...}", "200 with {\"erro\": ...}")), ("500", L("500 Internal Server Error", "500 Internal Server Error")), ("503", L("503 com Retry-After", "503 with Retry-After"))])],
     {"criar": "200", "metodo": "404", "fora": "200"},
     [teste(L("Criar pedido", "Create order"), 'POST /pedidos\nContent-Type: application/json\n\n{"item":"semente","qtd":12}',
        [caso({"criar": "201"}, "201 Created\nLocation: /pedidos/4531\n\n{\"id\":\"4531\",\"status\":\"recebido\"}", True),
         caso({"criar": "204"}, L("204 No Content · a estação não sabe o número do pedido nem onde consultá-lo", "204 No Content · the station doesn't know the order number or where to look it up"), False),
         caso({}, L("200 OK · o pedido foi criado? Ou alguém só leu? Nenhum Location para consultar", "200 OK · was the order created? Or did someone just read? No Location to follow"), False)]),
      teste(L("Apagar a coleção inteira", "Delete the whole collection"), "DELETE /pedidos",
        [caso({"metodo": "405a"}, "405 Method Not Allowed\nAllow: GET, POST", True),
         caso({"metodo": "405s"}, L("405 Method Not Allowed · sem Allow (a RFC 9110 exige o cabeçalho), o cliente não sabe o que é permitido", "405 Method Not Allowed · no Allow (RFC 9110 requires the header), so the client doesn't know what is allowed"), False),
         caso({}, L("404 Not Found · a estação conclui que a rota /pedidos sumiu e abre um chamado", "404 Not Found · the station concludes that /pedidos has vanished and opens a ticket"), False)]),
      teste(L("Consultar estoque às 10:15", "Check stock at 10:15"), "GET /estoque/semente",
        [caso({"fora": "503"}, "503 Service Unavailable\nRetry-After: 120\nContent-Type: application/problem+json", True),
         caso({"fora": "500"}, L("500 Internal Server Error · alerta de bug acordando o plantão, e o cliente não sabe quando voltar", "500 Internal Server Error · a bug alert wakes the on-call engineer, and the client doesn't know when to come back"), False),
         caso({}, L("200 OK · {\"erro\":\"estoque fora do ar\"} e um proxy guarda essa resposta em cache por 5 min", "200 OK · {\"erro\":\"estoque fora do ar\"} and a proxy caches that response for 5 min"), False)])],
     {"criar": "201", "metodo": "405a", "fora": "503"},
     L("**201 + Location** diz que algo foi criado e onde. **405 + Allow** diz que a rota existe, mas não com esse método, e lista os aceitos (o `Allow` é obrigatório no 405). **503 + Retry-After** diz que a indisponibilidade é temporária e quando voltar; 500 sugere um bug e não orienta o cliente. Cada status certo poupa uma conversa entre equipes.", "**201 + Location** says something was created and where. **405 + Allow** says the route exists, just not with that method, and lists the accepted ones (`Allow` is mandatory on a 405). **503 + Retry-After** says the outage is temporary and when to come back; 500 suggests a bug and gives the client no guidance. Each correct status saves a conversation between teams."),
     [L("Para cada teste, o que o cliente precisa saber para agir sem ligar para ninguém?", "For each test, what does the client need to know to act without calling anyone?"), L("A rota /pedidos existe; só não aceita DELETE. E a manutenção tem hora para acabar.", "/pedidos exists; it just doesn't accept DELETE. And the maintenance has an end time.")])],
  escolha(L("Uma estação reclama de erro intermitente. Leia a troca. Onde está o problema?", "A station reports an intermittent error. Read the exchange. Where is the problem?"),
     [(L("No cliente, que mandou um pedido malformado", "In the client, which sent a malformed request"), False, L("Pedido malformado daria 4xx. Um 5xx de gateway aponta para trás do portão.", "A malformed request would give a 4xx. A gateway 5xx points behind the gate.")),
      (L("No portão, que tem um bug no próprio código de roteamento", "In the gate, which has a bug in its own routing code"), False, L("Um bug no portão seria 500. O 504 diz que ele esperou outro serviço.", "A bug in the gate would be a 500. The 504 says it waited for another service.")),
      (L("No estoque, que não respondeu ao portão a tempo", "In the stock service, too slow to answer the gate"), True, L("Isso. 504 vindo do portão, depois de 30 s, e o detail do erro apontando o estoque.", "Right. A 504 from the gate, after 30 s, and the error detail pointing at the stock service."))],
     L("O `504 Gateway Timeout` vem do intermediário: ele não recebeu resposta a tempo do serviço de trás. A troca ajuda a achar quem: `Server` mostra quem respondeu e o `detail` do problem+json mostra quem demorou. Se fosse 502, o estoque teria respondido algo inválido.", "`504 Gateway Timeout` comes from the intermediary: it got no timely response from the service behind it. The exchange helps you find who: `Server` shows who answered and the problem+json `detail` shows who was slow. Had it been a 502, the stock service would have answered something invalid."),
     [L("Quem gerou a resposta, segundo o cabeçalho Server?", "Who generated the response, according to the Server header?"), L("504 é \"esperei o serviço de trás e ele não respondeu\".", "504 is \"I waited for the service behind me and it didn't answer\".")],
     contexto=troca(L("Troca registrada às 10:16", "Exchange logged at 10:16"), 'GET /estoque/semente HTTP/1.1\nHost: portao.atlas\nAccept: application/json\n\nHTTP/1.1 504 Gateway Timeout\nServer: portao-atlas\nContent-Type: application/problem+json\n\n{"title":"Gateway Timeout","status":504,"detail":"estoque:8080 não respondeu em 30 s"}')),
  L("O status certo, com os **cabeçalhos que o acompanham**, deixa o cliente agir sozinho: corrigir (4xx), esperar (429, 503) ou procurar atrás do portão (502, 504).", "The right status, with **the headers that go with it**, lets the client act on its own: fix the request (4xx), wait (429, 503) or look behind the gate (502, 504)."),
  [escolha(L("O cliente mandou `Content-Type: application/xml` e `Accept: application/json`. O servidor só lê JSON. Qual status?", "The client sent `Content-Type: application/xml` and `Accept: application/json`. The server only reads JSON. Which status?"),
     [(L("406 Not Acceptable", "406 Not Acceptable"), False, L("406 é sobre o Accept, e JSON de volta o servidor consegue dar.", "406 is about Accept, and the server can send JSON back.")),
      (L("400 Bad Request", "400 Bad Request"), False, L("Existe um código específico para formato de corpo não aceito.", "There's a specific code for an unaccepted body format.")),
      (L("415 Unsupported Media Type", "415 Unsupported Media Type"), True, L("Isso: o problema é o formato do corpo enviado.", "Right: the problem is the format of the body sent."))],
     L("Content-Type errado → 415. Accept impossível → 406.", "Wrong Content-Type → 415. Impossible Accept → 406."),
     [L("Qual cabeçalho descreve o corpo enviado?", "Which header describes the body sent?"), L("O servidor sabe responder JSON.", "The server can answer in JSON.")]),
   escolha(L("Token válido, mas a estação tenta ler dados de outra colônia. Qual status?", "Valid token, but the station tries to read another colony's data. Which status?"),
     [(L("403 Forbidden", "403 Forbidden"), True, L("Isso: sabemos quem é, e não pode.", "Right: we know who it is, and it isn't allowed.")),
      (L("401 Unauthorized", "401 Unauthorized"), False, L("401 é para credencial ausente ou inválida.", "401 is for a missing or invalid credential.")),
      (L("405 Method Not Allowed", "405 Method Not Allowed"), False, L("O método é aceito pela rota; falta permissão.", "The route accepts the method; permission is what's missing."))],
     L("Identidade conhecida, permissão negada: 403 (ou 404, para não revelar que o recurso existe).", "Known identity, permission denied: 403 (or 404, to avoid revealing that the resource exists)."),
     [L("O portão sabe quem é a estação?", "Does the gate know who the station is?"), L("Sim. Falta só a permissão.", "Yes. Only the permission is missing.")])],
  resumo=L("O portão responde 200 para tudo, e ninguém percebe as falhas.", "The gate answers 200 to everything, and nobody notices the failures.")))

M.append(missao("m01c", 1, L("O portão escrito à mão", "The gate written by hand"), "ruth",
  L("Sexta, 16:00. A Dona Ruth chama o Tico e você: \"Na bancada vocês escolheram opções. Segunda-feira o portão novo entra no ar, e ele é código de vocês.\" Ela abre o log do primeiro teste do Tico: a Estação Norte mandou `Content-Type: application/json; charset=utf-8` e levou **415**; um `DELETE /pedidos` levou **404**, e a estação abriu chamado dizendo que a rota tinha sumido. \"Cada resposta que vocês escreverem vai ser lida por uma máquina. Escrevam para ela.\"",
    "Friday, 16:00. Dona Ruth calls Tico and you over: \"On the workbench you picked options. On Monday the new gate goes live, and it's your code.\" She opens the log from Tico's first test: North Station sent `Content-Type: application/json; charset=utf-8` and got a **415**; a `DELETE /pedidos` got a **404**, and the station opened a ticket saying the route had vanished. \"Every response you write will be read by a machine. Write for it.\""),
  L("Um **handler** é uma função: recebe o pedido e devolve status, cabeçalhos e corpo. Antes de agir, ele responde a uma sequência de perguntas, e cada pergunta tem o seu status: a rota existe? (**404**); o método é aceito nesta rota? (**405**, com `Allow` listando os aceitos); o corpo veio num formato que eu leio? (**415**); dá para ler o corpo? (**400**); o cliente aceita o formato da minha resposta? (**406**). Só então ele age e responde **200**, ou **201** com `Location`. Valores de cabeçalho têm estrutura: `application/json; charset=utf-8` é o **tipo de mídia** `application/json` com um parâmetro, e o tipo não diferencia maiúsculas de minúsculas. Por isso se compara o tipo, nunca a string inteira. Os nomes de cabeçalho também não diferenciam maiúsculas (RFC 9110); nesta oficina eles já chegam em minúsculas.",
    "A **handler** is a function: it takes the request and returns a status, headers and a body. Before acting, it answers a sequence of questions, and each question has its own status: does the route exist? (**404**); does this route accept the method? (**405**, with `Allow` listing the accepted ones); is the body in a format I can read? (**415**); can the body be parsed? (**400**); will the client accept the format of my response? (**406**). Only then does it act and reply **200**, or **201** with `Location`. Header values have structure: `application/json; charset=utf-8` is the **media type** `application/json` with a parameter, and the type is case-insensitive. So you compare the type, never the whole string. Header names are case-insensitive too (RFC 9110); in this workshop they already arrive in lower case."),
  [termo(L("Handler", "Handler"), L("A função que recebe um pedido e devolve a resposta: status, cabeçalhos e corpo.", "The function that takes a request and returns the response: status, headers and body.")),
   termo(L("Tipo de mídia", "Media type"), L("O `tipo/subtipo` de um Content-Type, como application/json, sem os parâmetros depois do ponto e vírgula.", "The `type/subtype` of a Content-Type, such as application/json, without the parameters after the semicolon.")),
   termo(L("Faixa de mídia", "Media range"), L("Valor do Accept que pode cobrir vários tipos: `*/*` (qualquer um) ou `application/*` (qualquer subtipo).", "An Accept value that may cover several types: `*/*` (anything) or `application/*` (any subtype).")),
   termo(L("Allow", "Allow"), L("Cabeçalho que lista os métodos aceitos pela rota; obrigatório num 405.", "Header listing the methods the route accepts; mandatory on a 405."))],
  [oficina(L("Comece pelo caminho feliz. O Tico deixou o portão respondendo 200 para tudo. Escreva `tratar` para que `GET /pedidos/{id}` devolva o pedido guardado em `ctx.dados.pedidos` (ou **404** se ele não existir) e `POST /pedidos` crie um pedido com id de `ctx.novoId(\"ped\")`, guarde em `ctx.dados.pedidos` com `status: \"recebido\"` e responda **201** com `Location: /pedidos/{id}`. Toda resposta com corpo leva `Content-Type: application/json`.",
       "Start with the happy path. Tico left the gate answering 200 to everything. Write `tratar` so that `GET /pedidos/{id}` returns the order stored in `ctx.dados.pedidos` (or **404** if it doesn't exist) and `POST /pedidos` creates an order with an id from `ctx.novoId(\"ped\")`, stores it in `ctx.dados.pedidos` with `status: \"recebido\"` and replies **201** with `Location: /pedidos/{id}`. Every response with a body carries `Content-Type: application/json`."),
     r'''// Portão da Colônia Atlas, versão do Tico.
// ctx.dados.pedidos guarda os pedidos por id: { "ped_4512": { id, item, qtd, status } }
function tratar(pedido, ctx) {
  const pedidos = ctx.dados.pedidos;
  // TODO: GET /pedidos/{id} → 200 com o pedido, ou 404 se ele não existir
  // TODO: POST /pedidos → id de ctx.novoId("ped"), guardar, 201 com Location
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: { ok: true } };
}
''',
     [{"nome": L("Ler um pedido que existe devolve o pedido", "Reading an existing order returns the order"), "dados": {"pedidos": {"ped_4512": {"id": "ped_4512", "item": "semente", "qtd": 12, "status": "recebido"}}},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos/ped_4512"}, {"status": 200, "cabecalhos": {"Content-Type": "application/json"}, "campos": {"id": "ped_4512", "qtd": 12}})]},
      {"nome": L("Pedido que nunca existiu dá 404", "An order that never existed gives 404"), "dados": {"pedidos": {"ped_4512": {"id": "ped_4512", "item": "semente", "qtd": 12, "status": "recebido"}}},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos/ped_9999"}, {"status": 404})]},
      {"nome": L("Criar devolve 201 com Location, e o pedido pode ser lido depois", "Creating returns 201 with Location, and the order can be read afterwards"), "dados": {"pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": {"Content-Type": "application/json"}, "corpo": {"item": "semente", "qtd": 12}},
                        {"status": 201, "cabecalhos": {"Location": "/pedidos/ped_1"}, "campos": {"id": "ped_1", "status": "recebido", "qtd": 12}, "dados": {"pedidos.ped_1.item": "semente"}}),
                  passo({"metodo": "GET", "rota": "/pedidos/ped_1"}, {"status": 200, "campos": {"item": "semente", "qtd": 12}})]}],
     r'''function tratar(pedido, ctx) {
  const pedidos = ctx.dados.pedidos;
  const json = { "Content-Type": "application/json" };
  const [colecao, id] = pedido.caminho.split("/").filter(Boolean);

  if (colecao === "pedidos" && id && pedido.metodo === "GET") {
    if (!pedidos[id]) return { status: 404, cabecalhos: json, corpo: { erro: "pedido não encontrado" } };
    return { status: 200, cabecalhos: json, corpo: pedidos[id] };
  }
  if (colecao === "pedidos" && !id && pedido.metodo === "POST") {
    const novoId = ctx.novoId("ped");
    pedidos[novoId] = { id: novoId, item: pedido.corpo.item, qtd: pedido.corpo.qtd, status: "recebido" };
    return { status: 201, cabecalhos: { ...json, Location: "/pedidos/" + novoId }, corpo: pedidos[novoId] };
  }
  return { status: 404, cabecalhos: json, corpo: { erro: "rota não encontrada" } };
}
''',
     L("Separe o caminho em partes (`[\"pedidos\", \"ped_4512\"]`) e decida pela combinação de método e rota. O 201 diz que algo nasceu; o `Location` diz onde, e é por ele que a estação vai consultar o pedido depois. O id vem do servidor (`ctx.novoId`), nunca do corpo.",
       "Split the path into parts (`[\"pedidos\", \"ped_4512\"]`) and decide on the combination of method and route. The 201 says something was born; `Location` says where, and that's how the station will look the order up later. The id comes from the server (`ctx.novoId`), never from the body."),
     [L("Como você descobre, olhando só `pedido.caminho`, se o pedido é para a coleção ou para um item?", "Looking only at `pedido.caminho`, how do you tell whether the request is for the collection or for an item?"),
      L("`pedido.caminho.split(\"/\").filter(Boolean)` dá `[\"pedidos\"]` ou `[\"pedidos\", \"ped_4512\"]`. No POST: `const id = ctx.novoId(\"ped\")` e `cabecalhos: { Location: \"/pedidos/\" + id }`.", "`pedido.caminho.split(\"/\").filter(Boolean)` gives `[\"pedidos\"]` or `[\"pedidos\", \"ped_4512\"]`. In the POST: `const id = ctx.novoId(\"ped\")` and `cabecalhos: { Location: \"/pedidos/\" + id }`.")]),
   oficina(L("Agora o caso do chamado: a rota existe, o método é que não serve. Complete o portão: `GET /pedidos` lista os pedidos; `DELETE /pedidos/{id}` apaga e responde **204** (ou **404** se o pedido não existir). Método que a rota não aceita leva **405** com `Allow` exatamente assim: `GET, POST` em `/pedidos` e `GET, DELETE` em `/pedidos/{id}`. Rota que não existe continua **404**.",
       "Now the ticket case: the route exists, it's the method that doesn't fit. Finish the gate: `GET /pedidos` lists the orders; `DELETE /pedidos/{id}` deletes and replies **204** (or **404** if the order doesn't exist). A method the route doesn't accept gets **405** with `Allow` exactly like this: `GET, POST` on `/pedidos` and `GET, DELETE` on `/pedidos/{id}`. A route that doesn't exist is still **404**."),
     r'''function tratar(pedido, ctx) {
  const pedidos = ctx.dados.pedidos;
  const json = { "Content-Type": "application/json" };
  const [colecao, id] = pedido.caminho.split("/").filter(Boolean);

  if (colecao === "pedidos" && !id && pedido.metodo === "GET") {
    return { status: 200, cabecalhos: json, corpo: Object.values(pedidos) };
  }
  if (colecao === "pedidos" && !id && pedido.metodo === "POST") {
    const novoId = ctx.novoId("ped");
    pedidos[novoId] = { id: novoId, item: pedido.corpo.item, qtd: pedido.corpo.qtd, status: "recebido" };
    return { status: 201, cabecalhos: { ...json, Location: "/pedidos/" + novoId }, corpo: pedidos[novoId] };
  }
  if (colecao === "pedidos" && id && pedido.metodo === "GET") {
    if (!pedidos[id]) return { status: 404, cabecalhos: json, corpo: { erro: "pedido não encontrado" } };
    return { status: 200, cabecalhos: json, corpo: pedidos[id] };
  }
  // TODO: DELETE /pedidos/{id} → 204, ou 404 se o pedido não existir
  // TODO: método que a rota não aceita → 405 com Allow
  return { status: 404, cabecalhos: json, corpo: { erro: "não encontrado" } };
}
''',
     [{"nome": L("DELETE na coleção: 405 com Allow: GET, POST", "DELETE on the collection: 405 with Allow: GET, POST"), "dados": {"pedidos": {}},
       "passos": [passo({"metodo": "DELETE", "rota": "/pedidos"}, {"status": 405, "cabecalhos": {"Allow": "GET, POST"}})]},
      {"nome": L("PUT num pedido: 405 com Allow: GET, DELETE", "PUT on an order: 405 with Allow: GET, DELETE"), "dados": {"pedidos": {"ped_4512": {"id": "ped_4512", "item": "semente", "qtd": 12, "status": "recebido"}}},
       "passos": [passo({"metodo": "PUT", "rota": "/pedidos/ped_4512", "cabecalhos": {"Content-Type": "application/json"}, "corpo": {"item": "semente", "qtd": 40}}, {"status": 405, "cabecalhos": {"Allow": "GET, DELETE"}, "dados": {"pedidos.ped_4512.qtd": 12}})]},
      {"nome": L("Rota que não existe continua 404, sem Allow", "A route that doesn't exist is still 404, with no Allow"), "dados": {"pedidos": {}},
       "passos": [passo({"metodo": "GET", "rota": "/pedido/ped_4512"}, {"status": 404, "cabecalhos": {"Allow": False}}),
                  passo({"metodo": "DELETE", "rota": "/pedidos/ped_4512/itens"}, {"status": 404, "cabecalhos": {"Allow": False}})]},
      {"nome": L("DELETE apaga; repetir dá 404 e o pedido continua apagado", "DELETE deletes; repeating it gives 404 and the order stays deleted"), "dados": {"pedidos": {"ped_4512": {"id": "ped_4512", "item": "semente", "qtd": 12, "status": "recebido"}}},
       "passos": [passo({"metodo": "DELETE", "rota": "/pedidos/ped_4512"}, {"status": 204}),
                  passo({"metodo": "DELETE", "rota": "/pedidos/ped_4512"}, {"status": 404}),
                  passo({"metodo": "GET", "rota": "/pedidos/ped_4512"}, {"status": 404})]}],
     r'''// Métodos aceitos por rota: a mesma tabela decide o 405 e o valor do Allow.
const ACEITOS = { colecao: "GET, POST", item: "GET, DELETE" };

function tratar(pedido, ctx) {
  const pedidos = ctx.dados.pedidos;
  const json = { "Content-Type": "application/json" };
  const partes = pedido.caminho.split("/").filter(Boolean);

  if (partes[0] !== "pedidos" || partes.length > 2) {
    return { status: 404, cabecalhos: json, corpo: { erro: "rota não encontrada" } };
  }
  const rota = partes.length === 1 ? "colecao" : "item";
  if (!ACEITOS[rota].split(", ").includes(pedido.metodo)) {
    return { status: 405, cabecalhos: { ...json, Allow: ACEITOS[rota] }, corpo: { erro: "método não aceito nesta rota" } };
  }

  if (rota === "colecao") {
    if (pedido.metodo === "GET") return { status: 200, cabecalhos: json, corpo: Object.values(pedidos) };
    const id = ctx.novoId("ped");
    pedidos[id] = { id, item: pedido.corpo.item, qtd: pedido.corpo.qtd, status: "recebido" };
    return { status: 201, cabecalhos: { ...json, Location: "/pedidos/" + id }, corpo: pedidos[id] };
  }

  const id = partes[1];
  if (!pedidos[id]) return { status: 404, cabecalhos: json, corpo: { erro: "pedido não encontrado" } };
  if (pedido.metodo === "GET") return { status: 200, cabecalhos: json, corpo: pedidos[id] };
  delete pedidos[id];
  return { status: 204, cabecalhos: {} };
}
''',
     L("Primeiro descubra **qual rota** é; depois, se **o método serve** nela. Uma tabela de métodos por rota resolve as duas coisas e gera o `Allow` sem chance de divergir do comportamento. 404 fica para rota inexistente ou item que não existe; 405 diz \"a rota existe, use outro método\". O DELETE repetido responde 404 e continua idempotente: o estado final é o mesmo.",
       "First work out **which route** it is; then whether **the method fits** it. A table of methods per route handles both and generates `Allow` with no chance of drifting from the behaviour. 404 is for a route that doesn't exist or an item that doesn't exist; 405 says \"the route exists, use another method\". The repeated DELETE returns 404 and is still idempotent: the final state is the same."),
     [L("Em que ordem o portão deve perguntar: \"essa rota existe?\" e \"esse método serve aqui?\"", "In what order should the gate ask: \"does this route exist?\" and \"does this method fit here?\""),
      L("Algo como `const ACEITOS = { colecao: \"GET, POST\", item: \"GET, DELETE\" }` e, se o método não estiver na lista, `{ status: 405, cabecalhos: { Allow: ACEITOS[rota] } }`.", "Something like `const ACEITOS = { colecao: \"GET, POST\", item: \"GET, DELETE\" }` and, if the method isn't on the list, `{ status: 405, cabecalhos: { Allow: ACEITOS[rota] } }`.")]),
   escolha(L("O Tico conferia o corpo assim: `if (pedido.cabecalhos[\"content-type\"] !== \"application/json\") return 415`. Foi isso que barrou a Estação Norte. Qual conserto o Tico deve fazer?", "Tico was checking the body like this: `if (pedido.cabecalhos[\"content-type\"] !== \"application/json\") return 415`. That's what blocked North Station. Which fix should Tico make?"),
     [(L("Comparar só o tipo: antes do ;, sem espaços, em minúsculas", "Compare only the type: before the ;, trimmed, lower-cased"), True, L("Isso. `application/json; charset=utf-8` e `Application/JSON` são o mesmo tipo de mídia. O parâmetro e as maiúsculas não mudam o formato do corpo.", "Right. `application/json; charset=utf-8` and `Application/JSON` are the same media type. The parameter and the capitals don't change the body's format.")),
      (L("Trocar a comparação por includes(\"application/json\")", "Swap the comparison for includes(\"application/json\")"), False, L("Passa o charset, mas também aceita `application/json-patch+json`, que é outro formato, e o portão leria um JSON Patch como se fosse pedido.", "It lets the charset through, but it also accepts `application/json-patch+json`, which is a different format, and the gate would read a JSON Patch as if it were an order.")),
      (L("Manter: application/json não define o parâmetro charset", "Keep it: application/json doesn't define a charset parameter"), False, L("É verdade que a RFC 8259 não define charset para JSON, mas ela diz que o parâmetro não tem efeito, não que o pedido deve ser recusado. Muitas bibliotecas o mandam.", "It's true that RFC 8259 defines no charset for JSON, but it says the parameter has no effect, not that the request should be refused. Plenty of libraries send it."))],
     L("Content-Type tem estrutura: `tipo/subtipo` mais parâmetros opcionais depois de `;`. Compare o **tipo de mídia** (antes do `;`, sem espaços, em minúsculas) com igualdade exata. Igualdade da string inteira recusa clientes corretos; `includes` ou `startsWith` aceitam formatos diferentes, como `application/json-patch+json`.", "Content-Type has structure: `type/subtype` plus optional parameters after `;`. Compare the **media type** (before the `;`, trimmed, lower-cased) with exact equality. Equality on the whole string refuses correct clients; `includes` or `startsWith` accept different formats, such as `application/json-patch+json`."),
     [L("O que muda no corpo quando chega `; charset=utf-8` no fim do cabeçalho?", "What changes in the body when `; charset=utf-8` arrives at the end of the header?"),
      L("Pense em `application/json-patch+json`: ele contém o texto `application/json`, e não é JSON de pedido.", "Think about `application/json-patch+json`: it contains the text `application/json`, and it isn't an order JSON.")]),
   oficina(L("Agora escreva a negociação de formato do `POST /pedidos` (a rota e o método já foram conferidos antes de chegar aqui). Tipo de mídia do corpo diferente de `application/json` dá **415**; JSON ilegível (`pedido.corpo === undefined`) dá **400**; `Accept` presente que não aceite JSON (nem `application/json`, nem `application/*`, nem `*/*`) dá **406**. Sem `Accept`, o cliente aceita qualquer formato. Se tudo estiver certo, crie o pedido como antes: **201** com `Location`.",
       "Now write the format negotiation for `POST /pedidos` (route and method were already checked before reaching here). A body media type other than `application/json` gives **415**; unparseable JSON (`pedido.corpo === undefined`) gives **400**; an `Accept` that is present but doesn't accept JSON (neither `application/json`, `application/*` nor `*/*`) gives **406**. With no `Accept`, the client accepts any format. If all is well, create the order as before: **201** with `Location`."),
     r'''// Aqui só chega POST /pedidos: rota e método já foram conferidos.
function tratar(pedido, ctx) {
  const json = { "Content-Type": "application/json" };
  if (pedido.cabecalhos["content-type"] !== "application/json") {
    return { status: 415, cabecalhos: json, corpo: { erro: "envie application/json" } };
  }
  // TODO: JSON ilegível (pedido.corpo === undefined) → 400
  // TODO: Accept que não aceita JSON → 406
  const id = ctx.novoId("ped");
  ctx.dados.pedidos[id] = { id, item: pedido.corpo.item, qtd: pedido.corpo.qtd, status: "recebido" };
  return { status: 201, cabecalhos: { ...json, Location: "/pedidos/" + id }, corpo: ctx.dados.pedidos[id] };
}
''',
     [{"nome": L("charset=utf-8 continua sendo JSON", "charset=utf-8 is still JSON"), "dados": {"pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": {"Content-Type": "application/json; charset=utf-8"}, "corpo": {"item": "semente", "qtd": 12}}, {"status": 201, "cabecalhos": {"Location": "/pedidos/ped_1"}})]},
      {"nome": L("Maiúsculas e uma lista no Accept não atrapalham", "Capitals and a list in Accept don't get in the way"), "dados": {"pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": {"Content-Type": "Application/JSON", "Accept": "text/html, application/json;q=0.9"}, "corpo": {"item": "folha", "qtd": 40}}, {"status": 201, "cabecalhos": {"Location": "/pedidos/ped_1"}})]},
      {"nome": L("Formulário e JSON Patch não são JSON de pedido: 415", "A form and JSON Patch aren't order JSON: 415"), "dados": {"pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": {"Content-Type": "application/x-www-form-urlencoded"}, "corpo": "item=semente&qtd=12"}, {"status": 415}),
                  passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": {"Content-Type": "application/json-patch+json"}, "corpo": [{"op": "add", "path": "/qtd", "value": 12}]}, {"status": 415, "dados": {"pedidos": {}}})]},
      {"nome": L("JSON cortado no meio: 400", "JSON cut off midway: 400"), "dados": {"pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": {"Content-Type": "application/json"}, "corpo": "{\"item\":\"semente\",\"qtd\":12,"}, {"status": 400, "dados": {"pedidos": {}}})]},
      {"nome": L("Accept só XML: 406; Accept */*: 201", "Accept XML only: 406; Accept */*: 201"), "dados": {"pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": {"Content-Type": "application/json", "Accept": "application/xml"}, "corpo": {"item": "semente", "qtd": 12}}, {"status": 406, "dados": {"pedidos": {}}}),
                  passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": {"Content-Type": "application/json", "Accept": "*/*"}, "corpo": {"item": "semente", "qtd": 12}}, {"status": 201, "cabecalhos": {"Location": "/pedidos/ped_1"}})]}],
     r'''// "application/json; charset=utf-8" → "application/json"
const tipoDeMidia = (valor) => (valor || "").split(";")[0].trim().toLowerCase();

function problema(status, title) {
  return { status, cabecalhos: { "Content-Type": "application/problem+json" }, corpo: { title, status } };
}

function aceitaJson(accept) {
  if (!accept) return true; // sem Accept, qualquer formato serve
  return accept.split(",").map(tipoDeMidia)
    .some((t) => t === "application/json" || t === "application/*" || t === "*/*");
}

function tratar(pedido, ctx) {
  if (tipoDeMidia(pedido.cabecalhos["content-type"]) !== "application/json") return problema(415, "O corpo precisa ser application/json");
  if (pedido.corpo === undefined) return problema(400, "JSON malformado");
  if (!aceitaJson(pedido.cabecalhos["accept"])) return problema(406, "Só respondemos em application/json");

  const id = ctx.novoId("ped");
  ctx.dados.pedidos[id] = { id, item: pedido.corpo.item, qtd: pedido.corpo.qtd, status: "recebido" };
  return { status: 201, cabecalhos: { "Content-Type": "application/json", Location: "/pedidos/" + id }, corpo: ctx.dados.pedidos[id] };
}
''',
     L("Uma função `tipoDeMidia` resolve as duas pontas: o Content-Type do pedido e cada item do Accept (`text/html, application/json;q=0.9` vira `[\"text/html\", \"application/json\"]`). As recusas vêm **antes** de criar qualquer coisa, então nenhum id é gasto e nada é gravado. Um Accept completo também tem `q=0`, que exclui um tipo; um portão de produção usa uma biblioteca de negociação para isso.",
       "One `tipoDeMidia` function handles both ends: the request's Content-Type and each item in Accept (`text/html, application/json;q=0.9` becomes `[\"text/html\", \"application/json\"]`). The refusals come **before** anything is created, so no id is used up and nothing is stored. Full Accept handling also has `q=0`, which excludes a type; a production gate uses a negotiation library for that."),
     [L("Quais partes do Content-Type e de cada item do Accept importam para decidir o formato?", "Which parts of the Content-Type and of each Accept item matter for deciding the format?"),
      L("`const tipoDeMidia = (v) => (v || \"\").split(\";\")[0].trim().toLowerCase()`; no Accept, faça `split(\",\")` e confira cada item com `some`.", "`const tipoDeMidia = (v) => (v || \"\").split(\";\")[0].trim().toLowerCase()`; for Accept, `split(\",\")` and check each item with `some`.")])],
  oficina(L("Caso novo: o estoque entra em manutenção programada até o instante `ctx.dados.manutencaoAte` (em ms, ou `null` se não houver manutenção). Escreva `GET /estoque/{item}`: durante a manutenção, **503** em `application/problem+json` com `Retry-After` em **segundos inteiros, arredondados para cima**, até o fim (use `ctx.agora()`). Fora dela, **200** com `{ item, qtd }` de `ctx.dados.estoque`, sem `Retry-After`, ou **404** se o item não existir.",
       "New case: the stock service goes into planned maintenance until the instant `ctx.dados.manutencaoAte` (in ms, or `null` if there's no maintenance). Write `GET /estoque/{item}`: during maintenance, **503** in `application/problem+json` with `Retry-After` in **whole seconds, rounded up**, until the end (use `ctx.agora()`). Outside it, **200** with `{ item, qtd }` from `ctx.dados.estoque`, with no `Retry-After`, or **404** if the item doesn't exist."),
     r'''function tratar(pedido, ctx) {
  const item = pedido.caminho.split("/")[2];
  const { manutencaoAte, estoque } = ctx.dados;
  if (manutencaoAte && ctx.agora() < manutencaoAte) {
    // TODO: 503 com Retry-After (segundos inteiros que faltam, para cima)
    return { status: 500, cabecalhos: {}, corpo: { erro: "estoque em manutenção" } };
  }
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: { item, qtd: estoque[item] } };
}
''',
     [{"nome": L("Durante a manutenção: 503 com Retry-After arredondado para cima", "During maintenance: 503 with Retry-After rounded up"), "dados": {"manutencaoAte": 1797850890400, "estoque": {"semente": 340}},
       "passos": [passo({"metodo": "GET", "rota": "/estoque/semente"}, {"status": 503, "cabecalhos": {"Retry-After": "91", "Content-Type": "application/problem+json"}})]},
      {"nome": L("31 s depois, a espera encolhe", "31 s later, the wait shrinks"), "dados": {"manutencaoAte": 1797850890400, "estoque": {"semente": 340}},
       "passos": [passo({"metodo": "GET", "rota": "/estoque/semente"}, {"status": 503, "cabecalhos": {"Retry-After": "91"}}),
                  passo({"metodo": "GET", "rota": "/estoque/semente"}, {"status": 503, "cabecalhos": {"Retry-After": "60"}}, avancar=31)]},
      {"nome": L("Depois da manutenção: 200 sem Retry-After", "After maintenance: 200 with no Retry-After"), "dados": {"manutencaoAte": 1797850890400, "estoque": {"semente": 340}},
       "passos": [passo({"metodo": "GET", "rota": "/estoque/semente"}, {"status": 200, "cabecalhos": {"Retry-After": False}, "campos": {"item": "semente", "qtd": 340}}, avancar=91)]},
      {"nome": L("Sem manutenção, item que não existe dá 404", "With no maintenance, an item that doesn't exist gives 404"), "dados": {"manutencaoAte": None, "estoque": {"semente": 340}},
       "passos": [passo({"metodo": "GET", "rota": "/estoque/semente"}, {"status": 200, "campos": {"qtd": 340}}),
                  passo({"metodo": "GET", "rota": "/estoque/ouro"}, {"status": 404})]}],
     r'''function problema(status, title, extras = {}) {
  return { status, cabecalhos: { "Content-Type": "application/problem+json", ...extras }, corpo: { title, status } };
}

function tratar(pedido, ctx) {
  const item = pedido.caminho.split("/")[2];
  const { manutencaoAte, estoque } = ctx.dados;
  const agora = ctx.agora();

  if (manutencaoAte && agora < manutencaoAte) {
    const segundos = Math.ceil((manutencaoAte - agora) / 1000);
    return problema(503, "Estoque em manutenção programada", { "Retry-After": String(segundos) });
  }
  if (!(item in estoque)) return problema(404, "Item não encontrado");
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: { item, qtd: estoque[item] } };
}
''',
     L("Manutenção é indisponibilidade temporária: **503**, e o `Retry-After` diz quando voltar. A conta usa o relógio do servidor: `(manutencaoAte - agora) / 1000`, arredondado **para cima**. Com 90,4 s restantes, arredondar para baixo (90) faria o cliente voltar 0,4 s cedo demais e levar outro 503. Um 500 aqui acordaria o plantão por um bug que não existe.",
       "Maintenance is temporary unavailability: **503**, and `Retry-After` says when to come back. The sum uses the server's clock: `(manutencaoAte - agora) / 1000`, rounded **up**. With 90.4 s left, rounding down (90) would make the client return 0.4 s too early and get another 503. A 500 here would wake the on-call engineer for a bug that doesn't exist."),
     [L("Quantos segundos faltam no primeiro pedido, e por que arredondar para baixo seria um problema?", "How many seconds are left at the first request, and why would rounding down be a problem?"),
      L("`Math.ceil((manutencaoAte - ctx.agora()) / 1000)` e, no cabeçalho, `\"Retry-After\": String(segundos)`.", "`Math.ceil((manutencaoAte - ctx.agora()) / 1000)` and, in the header, `\"Retry-After\": String(segundos)`.")]),
  L("Responda na ordem: rota (404), método (405 + Allow), formato do corpo (415), corpo legível (400), formato da resposta (406); e compare tipos de mídia, nunca a string inteira.", "Answer in order: route (404), method (405 + Allow), body format (415), parseable body (400), response format (406); and compare media types, never the whole string."),
  [escolha(L("`Content-Type: Application/JSON; charset=UTF-8` chega num portão que só lê JSON. O que ele deve fazer?", "`Content-Type: Application/JSON; charset=UTF-8` reaches a gate that only reads JSON. What should it do?"),
     [(L("Aceitar: é o tipo application/json", "Accept it: it's the application/json type"), True, L("Isso. Tipo de mídia não diferencia maiúsculas, e o parâmetro não muda o formato.", "Right. Media types are case-insensitive, and the parameter doesn't change the format.")),
      (L("Recusar com 415 por causa das maiúsculas", "Refuse with 415 because of the capitals"), False, L("Tipo e subtipo não diferenciam maiúsculas de minúsculas.", "Type and subtype are case-insensitive.")),
      (L("Recusar com 400 por causa do charset", "Refuse with 400 because of the charset"), False, L("O parâmetro não torna o corpo ilegível.", "The parameter doesn't make the body unparseable."))],
     L("Compare o tipo de mídia normalizado: antes do `;`, sem espaços, em minúsculas.", "Compare the normalised media type: before the `;`, trimmed, lower-cased."),
     [L("O que vem antes do ponto e vírgula?", "What comes before the semicolon?"), L("Ponha em minúsculas e compare.", "Lower-case it and compare.")]),
   escolha(L("`DELETE /pedidos` numa API em que a coleção só aceita GET e POST. Qual resposta?", "`DELETE /pedidos` on an API where the collection only accepts GET and POST. Which response?"),
     [(L("404 Not Found", "404 Not Found"), False, L("A rota existe; dizer 404 faz o cliente achar que ela sumiu.", "The route exists; a 404 makes the client think it has vanished.")),
      (L("405 com Allow: GET, POST", "405 with Allow: GET, POST"), True, L("Isso: rota existe, método não, e o Allow diz o que serve.", "Right: the route exists, the method doesn't fit, and Allow says what does.")),
      (L("400 Bad Request", "400 Bad Request"), False, L("O pedido é bem formado; o método é que não é aceito ali.", "The request is well formed; it's the method that isn't accepted there."))],
     L("Rota existe e método não: 405, sempre com Allow.", "Route exists, method doesn't fit: 405, always with Allow."),
     [L("A rota /pedidos existe?", "Does /pedidos exist?"), L("Qual cabeçalho é obrigatório nesse status?", "Which header is mandatory with that status?")])],
  resumo=L("O portão novo é código: ele precisa escolher sozinho entre 201, 404, 405, 415, 400 e 406.", "The new gate is code: it has to choose on its own between 201, 404, 405, 415, 400 and 406."),
  oficina=True))

# ======================= Mundo 2 · Contracts =======================
M.append(missao("m02a", 2, L("Rotas que são substantivos", "Routes that are nouns"), "ruth",
  L("A Dona Ruth abre a lista de rotas do estoque: `/getEstoque`, `/criarItem`, `/itens/apagar?id=77`, `/colonias/sul/pedidos/4512/itens/3/lotes/9`. Depois mostra o incidente de março: uma parceira em Lisboa leu `\"criado\": \"14/03/2026 09:30\"` como horário de Lisboa, quando era de Brasília, e um aplicativo somou preços `19.9` e cobrou `59.699999999999996`. \"Ninguém errou de propósito\", ela diz. \"O contrato deixou espaço para errar.\"",
    "Dona Ruth opens the stock service's route list: `/getEstoque`, `/criarItem`, `/itens/apagar?id=77`, `/colonias/sul/pedidos/4512/itens/3/lotes/9`. Then she brings up the March incident: a partner in Lisbon read `\"criado\": \"14/03/2026 09:30\"` as Lisbon time when it was Brasília time, and an app added up `19.9` prices and charged `59.699999999999996`. \"Nobody got it wrong on purpose,\" she says. \"The contract left room for mistakes.\""),
  L("Numa API orientada a recursos, a **rota nomeia uma coisa** e o **método diz a ação**: `GET /itens`, `POST /itens`, `DELETE /itens/semente-77`. Coleções no plural, itens pelo id, aninhamento **raso** (um nível, quando a relação é de posse). Verbo na URL (`/criarItem`) é cheiro de RPC disfarçado. Na **representação JSON**, cada campo precisa de um significado único: datas em **ISO 8601 / RFC 3339 com fuso** (`2026-03-14T09:30:00-03:00`), dinheiro como **inteiro na unidade menor da moeda** (centavos no real; o iene não tem casas decimais, e a ISO 4217 diz quantas cada moeda tem) ou **string decimal** (nunca float), ids **opacos** e, de preferência, em string, e uma regra clara para **null versus ausente**. O offset fixa um instante; para um evento futuro em hora local, como a coleta das 9h em Lisboa, guarde também o fuso IANA (`Europe/Lisbon`), porque o offset muda com o horário de verão.",
    "In a resource-oriented API, the **path names a thing** and the **method says the action**: `GET /itens`, `POST /itens`, `DELETE /itens/semente-77`. Plural collections, items by id, **shallow** nesting (one level, where the relationship is ownership). A verb in the URL (`/criarItem`) smells of disguised RPC. In the **JSON representation**, every field needs a single meaning: dates in **ISO 8601 / RFC 3339 with an offset** (`2026-03-14T09:30:00-03:00`), money as an **integer in the currency's minor unit** (cents for the real; the yen has no decimals, and ISO 4217 says how many each currency has) or a **decimal string** (never a float), **opaque** ids, preferably as strings, and a clear rule for **null versus absent**. An offset pins down an instant; for a future event in local time, such as the 9am pickup in Lisbon, store the IANA time zone as well (`Europe/Lisbon`), because the offset changes with summer time."),
  [termo(L("Recurso", "Resource"), L("A coisa que a rota nomeia: um pedido, a coleção de itens, um lote.", "The thing a path names: an order, the collection of items, a batch.")),
   termo(L("Representação", "Representation"), L("O formato em que o recurso viaja, como um objeto JSON.", "The format a resource travels in, such as a JSON object.")),
   termo(L("RFC 3339", "RFC 3339"), L("Perfil do ISO 8601 para data e hora na internet, sempre com fuso (Z ou ±hh:mm).", "ISO 8601 profile for internet date-times, always with an offset (Z or ±hh:mm).")),
   termo(L("Id opaco", "Opaque id"), L("Identificador que o cliente só guarda e devolve, sem deduzir nada dele.", "An identifier the client only stores and sends back, inferring nothing from it."))],
  [classificar(L("Revise a lista de rotas do estoque. Quais seguem o desenho por recursos e quais têm cheiro?", "Review the stock service's route list. Which follow resource design and which smell?"),
     [("ok", L("Recurso + método", "Resource + method")), ("cheiro", L("Cheiro de projeto", "Design smell"))],
     [(L("GET /itens", "GET /itens"), "ok"),
      (L("POST /criarItem", "POST /criarItem"), "cheiro"),
      (L("GET /itens/semente-77", "GET /itens/semente-77"), "ok"),
      (L("POST /itens/apagar?id=77", "POST /itens/apagar?id=77"), "cheiro"),
      (L("GET /getEstoqueTotal", "GET /getEstoqueTotal"), "cheiro"),
      (L("GET /colonias/sul/pedidos", "GET /colonias/sul/pedidos"), "ok"),
      (L("DELETE /itens/semente-77", "DELETE /itens/semente-77"), "ok")],
     L("Quando o verbo vai para a URL, o método HTTP perde o sentido e cada rota vira um caso especial: caches, permissões por método e documentação deixam de ajudar. `DELETE /itens/semente-77` diz tudo que `POST /itens/apagar?id=77` diz, e ainda é idempotente. O total do estoque pode ser um recurso também: `GET /estoque/resumo`.", "When the verb moves into the URL, the HTTP method loses its meaning and each route becomes a special case: caching, per-method permissions and documentation stop helping. `DELETE /itens/semente-77` says everything `POST /itens/apagar?id=77` says, and it's idempotent too. The stock total can be a resource as well: `GET /estoque/resumo`."),
     [L("Procure verbos escritos dentro da rota.", "Look for verbs written inside the path."), L("get, criar, apagar: quem deveria dizer isso é o método.", "get, criar, apagar: the method should be saying that.")]),
   escolha(L("A rota `/colonias/sul/pedidos/4512/itens/3/lotes/9` aparece em 14 telas. O lote 9 tem id único em toda a colônia. Como a Dona Ruth deve redesenhar?", "The path `/colonias/sul/pedidos/4512/itens/3/lotes/9` appears on 14 screens. Batch 9 has an id that is unique across the colony. How should Dona Ruth redesign it?"),
     [(L("Manter, porque mostra toda a hierarquia", "Keep it, because it shows the whole hierarchy"), False, L("Cada nível extra obriga o cliente a conhecer quatro ids para ler um lote, e qualquer mudança de dono quebra a URL.", "Each extra level forces the client to know four ids to read one batch, and any change of owner breaks the URL.")),
      (L("Expor /lotes/9 e aninhar só um nível", "Expose /lotes/9 and nest just one level"), True, L("Isso. Se o id é único, o lote é endereçável sozinho. O aninhamento raso fica para listar o que pertence a algo, como /pedidos/4512/itens.", "Right. If the id is unique, the batch is addressable on its own. Shallow nesting stays for listing what belongs to something, like /pedidos/4512/itens.")),
      (L("Trocar por GET /lotes?caminho=sul.4512.3.9", "Replace it with GET /lotes?caminho=sul.4512.3.9"), False, L("Só esconde a mesma hierarquia profunda numa string que o cliente tem que montar.", "It just hides the same deep hierarchy in a string the client has to build."))],
     L("Regra prática: **no máximo um nível de aninhamento** (`/pedidos/{id}/itens`), e todo recurso com id global tem a própria rota curta (`/lotes/{id}`). URLs profundas acoplam o cliente à estrutura interna.", "Rule of thumb: **at most one level of nesting** (`/pedidos/{id}/itens`), and every resource with a global id gets its own short route (`/lotes/{id}`). Deep URLs couple the client to the internal structure."),
     [L("Se o id do lote já é único, para que servem os outros ids na URL?", "If the batch id is already unique, what are the other ids in the URL for?"), L("Aninhe para listar o que pertence a algo; não para achar um item.", "Nest to list what belongs to something, not to find an item.")]),
   escolha(L("Cancelar um pedido guarda o motivo, a data e uma taxa de 5%. O pedido cancelado continua aparecendo no histórico. Qual rota representa isso melhor?", "Cancelling an order records the reason, the date and a 5% fee. The cancelled order still shows in the history. Which route represents this best?"),
     [(L("DELETE /pedidos/4512", "DELETE /pedidos/4512"), False, L("DELETE diz que o recurso deixa de existir, mas o pedido continua no histórico, com motivo e taxa.", "DELETE says the resource stops existing, but the order stays in the history, with a reason and a fee.")),
      (L("POST /cancelarPedido com {\"id\": 4512}", "POST /cancelarPedido with {\"id\": 4512}"), False, L("É uma chamada de procedimento com verbo na URL; o pedido nem aparece no caminho.", "It's a procedure call with a verb in the URL; the order doesn't even appear in the path.")),
      (L("POST /pedidos/4512/cancelamento", "POST /pedidos/4512/cancelamento"), True, L("Isso. O cancelamento vira um sub-recurso que nasce com dados próprios (motivo, taxa) e pode ser lido depois.", "Right. The cancellation becomes a sub-resource born with its own data (reason, fee) that can be read later."))],
     L("Ação que não cabe em CRUD costuma ser **um substantivo escondido**: cancelamento, aprovação, estorno. Modelar como sub-recurso dá um lugar para os dados da ação e um 201 com `Location`. Um `PATCH` em `status` também serve quando não há dados extras.", "An action that doesn't fit CRUD is usually **a hidden noun**: cancellation, approval, refund. Modelling it as a sub-resource gives the action's data a home and a 201 with `Location`. A `PATCH` on `status` also works when there's no extra data."),
     [L("O cancelamento tem dados próprios? Então ele é uma coisa.", "Does the cancellation have its own data? Then it's a thing."), L("Coisa que nasce dentro de um pedido: POST num sub-recurso do pedido.", "A thing born inside an order: POST to a sub-resource of the order.")]),
   numero(L("O estoque cobra R$ 19,90 por saco. Um pedido tem 3 sacos e frete de R$ 7,35. Qual número inteiro vai no campo `total_centavos`?", "The stock service charges R$ 19.90 per bag. An order has 3 bags and R$ 7.35 shipping. Which integer goes in the `total_centavos` field?"),
     6705, L("Em centavos, tudo é inteiro e a conta é exata: 3 × 1990 = 5970; 5970 + 735 = **6705**. Em float, 19.9 × 3 dá 59.699999999999996, porque 19,9 não tem representação binária exata.", "In cents, everything is an integer and the arithmetic is exact: 3 × 1990 = 5970; 5970 + 735 = **6705**. In floating point, 19.9 × 3 gives 59.699999999999996, because 19.9 has no exact binary representation."),
     [L("Converta cada preço para centavos antes de somar.", "Convert each price to cents before adding."), L("R$ 19,90 = 1990 centavos; R$ 7,35 = 735.", "R$ 19.90 = 1990 cents; R$ 7.35 = 735.")],
     tolerancia=0, unidade=L("centavos", "cents"), dica_erro=L("Confira: 3 × 1990 mais 735.", "Check: 3 × 1990 plus 735.")),
   multipla(L("Esta é a resposta atual de GET /pedidos/4512. Marque cada campo que **vai causar erro em algum cliente**.", "This is the current response for GET /pedidos/4512. Tick every field that **will cause a bug in some client**."),
     [(L('"id": 9007199254740993', '"id": 9007199254740993'), True),
      (L('"criado": "14/03/2026 09:30"', '"criado": "14/03/2026 09:30"'), True),
      (L('"preco": 19.9', '"preco": 19.9'), True),
      (L('"Status", "dataEntrega" e "nota_fiscal" na mesma resposta', '"Status", "dataEntrega" and "nota_fiscal" in the same response'), True),
      (L('"entregue_em": null, documentado como "ainda não entregue"', '"entregue_em": null, documented as "not delivered yet"'), False),
      (L('"moeda": "BRL"', '"moeda": "BRL"'), False)],
     L("O id passa de 2⁵³ − 1 (9.007.199.254.740.991): em JavaScript, `JSON.parse` lê 9007199254740992 e o cliente busca **outro pedido**. A data não tem fuso nem formato padrão. O preço em float acumula erro. Três convenções de nome obrigam o cliente a adivinhar. Já `null` documentado é uma informação válida, e `moeda` em ISO 4217 é exatamente o que se quer.", "The id exceeds 2⁵³ − 1 (9,007,199,254,740,991): in JavaScript, `JSON.parse` reads 9007199254740992 and the client fetches **a different order**. The date has no offset and no standard format. The float price accumulates error. Three naming conventions force the client to guess. A documented `null`, though, is valid information, and an ISO 4217 `moeda` is exactly what you want."),
     [L("Imagine um cliente em JavaScript, outro em Lisboa e outro somando valores.", "Picture a client in JavaScript, another in Lisbon and another adding up amounts."), L("Números inteiros acima de 2⁵³ perdem precisão num double.", "Integers above 2⁵³ lose precision in a double.")],
     contexto=troca(L("GET /pedidos/4512", "GET /pedidos/4512"), '{\n  "id": 9007199254740993,\n  "criado": "14/03/2026 09:30",\n  "preco": 19.9,\n  "moeda": "BRL",\n  "Status": "ENTREGUE",\n  "dataEntrega": "2026-03-15",\n  "nota_fiscal": "NF-118",\n  "entregue_em": null\n}')),
   escolha(L("O aplicativo da Estação Sul, em TypeScript, quebra às vezes: o campo `desconto` ora vem como `null`, ora nem aparece. Qual regra a colônia deve adotar e documentar?", "South Station's TypeScript app breaks now and then: the `desconto` field sometimes comes as `null`, sometimes doesn't appear at all. Which rule should the colony adopt and document?"),
     [(L("Sempre enviar o campo; sem desconto, enviar null", "Always send the field; with no discount, send null"), True, L("Isso. Forma estável: o cliente sempre acha a chave, e null tem um significado único e documentado.", "Right. A stable shape: the client always finds the key, and null has one documented meaning.")),
      (L("Omitir o campo quando vazio, para economizar bytes", "Omit the field when empty, to save bytes"), False, L("A economia é irrisória, e o cliente passa a tratar dois casos para dizer a mesma coisa.", "The saving is negligible, and the client now handles two cases that mean the same thing.")),
      (L("Enviar \"\" quando não houver desconto", "Send \"\" when there's no discount"), False, L("String vazia num campo numérico troca o tipo do campo, e o cliente que soma quebra.", "An empty string in a numeric field changes the field's type, and any client doing arithmetic breaks."))],
     L("Escolha um significado e mantenha. Uma convenção comum em respostas: **o campo sempre aparece; null quer dizer \"não há valor\"**. Ausência fica reservada para casos explícitos, como quando o cliente pediu só alguns campos. Em atualizações parciais, null e ausente significam coisas diferentes, e isso volta na próxima missão.", "Pick one meaning and stick to it. A common convention in responses: **the field always appears; null means \"there is no value\"**. Absence is kept for explicit cases, such as when the client asked for only some fields. In partial updates, null and absent mean different things, and that comes back in the next mission."),
     [L("Quantos casos o cliente tem que tratar em cada regra?", "How many cases does the client have to handle under each rule?"), L("A forma da resposta deveria ser a mesma em todo pedido.", "The response's shape should be the same on every request.")]),
   escolha(L("A parceira de Lisboa quer uma coleta recorrente: toda segunda às 09:00, hora de Lisboa, de fevereiro a junho. Hoje é fevereiro, e Lisboa está em +00:00. Como a API deve guardar o horário da coleta?", "The Lisbon partner wants a recurring pickup: every Monday at 09:00 Lisbon time, from February to June. It's February now, and Lisbon is on +00:00. How should the API store the pickup time?"),
     [(L('"09:00:00+00:00", o offset de hoje', '"09:00:00+00:00", today\'s offset'), False, L("No fim de março Lisboa passa a +01:00, e a coleta passa a acontecer às 10:00 locais, toda semana, até alguém reclamar.", "At the end of March Lisbon moves to +01:00, and the pickup starts happening at 10:00 local time, every week, until someone complains.")),
      (L('"09:00" com o fuso "Europe/Lisbon"', '"09:00" with the time zone "Europe/Lisbon"'), True, L("Isso. Hora local mais fuso IANA deixam a biblioteca calcular o offset certo de cada segunda: +00:00 até março, +01:00 depois.", "Right. Local time plus an IANA time zone lets the library work out the correct offset for each Monday: +00:00 until March, +01:00 after that.")),
      (L('"09:00Z", tudo em UTC por segurança', '"09:00Z", everything in UTC to be safe'), False, L("UTC serve para instantes. Aqui a regra é a hora de Lisboa, e no verão 09:00 UTC são 10:00 lá.", "UTC is for instants. Here the rule is Lisbon time, and in summer 09:00 UTC is 10:00 there."))],
     L("Instante que já aconteceu, ou único: **RFC 3339 com offset** (ou UTC). Evento futuro em hora local, ainda mais se repete: **hora local + fuso IANA** (`Europe/Lisbon`), e o instante é calculado perto da hora, com a tabela de fusos atualizada. O offset é consequência do fuso numa data, não um dado fixo; países mudam regras de horário de verão com poucos meses de aviso.", "An instant that has already happened, or a one-off: **RFC 3339 with an offset** (or UTC). A future event in local time, especially a recurring one: **local time + IANA time zone** (`Europe/Lisbon`), with the instant worked out close to the time, using an up-to-date time zone table. The offset follows from the zone on a given date; it isn't fixed data, and countries change their summer time rules with only a few months' notice."),
     [L("O offset de Lisboa é o mesmo em fevereiro e em junho?", "Is Lisbon's offset the same in February and in June?"), L("Lisboa usa +00:00 no inverno e +01:00 no verão. Guarde o que não muda: a hora local e o nome do fuso.", "Lisbon uses +00:00 in winter and +01:00 in summer. Store what doesn't change: the local time and the zone's name.")]),
   bancada(L("Ajuste a representação do pedido para que os três clientes parceiros leiam o mesmo pedido sem erro.", "Set up the order representation so the three partner clients read the same order without errors."),
     [("preco", L("Preço", "Price"), [("float", L('"preco": 19.9', '"preco": 19.9')), ("centavos", L('"preco_centavos": 1990', '"preco_centavos": 1990')), ("texto", L('"preco": "R$ 19,90"', '"preco": "R$ 19,90"'))]),
      ("data", L("Data de criação", "Creation date"), [("local", L('"14/03/2026 09:30"', '"14/03/2026 09:30"')), ("iso", L('"2026-03-14T09:30:00-03:00"', '"2026-03-14T09:30:00-03:00"')), ("semfuso", L('"2026-03-14T09:30:00"', '"2026-03-14T09:30:00"'))]),
      ("id", L("Id do pedido", "Order id"), [("numero", L("9007199254740993 (número)", "9007199254740993 (number)")), ("string", L('"9007199254740993" (string)', '"9007199254740993" (string)'))])],
     {"preco": "float", "data": "local", "id": "numero"},
     [teste(L("App em JavaScript soma 3 sacos", "JavaScript app adds up 3 bags"), "GET /pedidos/9007199254740993\n(o app soma preco × 3)",
        [caso({"preco": "centavos"}, L("Total: 5970 centavos = R$ 59,70", "Total: 5970 cents = R$ 59.70"), True),
         caso({"preco": "texto"}, L("Total: NaN · o app não sabe converter \"R$ 19,90\" (vírgula, símbolo e moeda no mesmo texto)", "Total: NaN · the app can't parse \"R$ 19,90\" (comma, symbol and currency in one string)"), False),
         caso({}, L("Total: 59.699999999999996 · a nota fiscal recusa o valor", "Total: 59.699999999999996 · the invoice system rejects the amount"), False)]),
      teste(L("Parceira em Lisboa agenda a coleta", "Lisbon partner schedules the pickup"), "GET /pedidos/9007199254740993\n(a parceira converte criado para o horário de Lisboa)",
        [caso({"data": "iso"}, L("Criado às 12:30 em Lisboa (09:30 em Brasília) · coleta agendada certa", "Created at 12:30 in Lisbon (09:30 in Brasília) · pickup scheduled correctly"), True),
         caso({"data": "semfuso"}, L("Criado às 09:30 em Lisboa · sem fuso, a biblioteca assumiu o horário local; coleta 3 h adiantada", "Created at 09:30 in Lisbon · with no offset, the library assumed local time; pickup 3 h early"), False),
         caso({}, L("Criado em 3 de fevereiro de 2027 · a biblioteca leniente leu 14/03 como mês/dia e “rolou” o mês 14 para fevereiro do ano seguinte", "Created on 3 February 2027 · the lenient library read 14/03 as month/day and “rolled” month 14 over into February of the next year"), False)]),
      teste(L("Painel busca o pedido pelo id recebido", "Dashboard fetches the order by the id it received"), "JSON.parse(resposta).id → GET /pedidos/{id}",
        [caso({"id": "string"}, "GET /pedidos/9007199254740993 → 200 OK", True),
         caso({}, L("GET /pedidos/9007199254740992 → 200 OK · **pedido de outra estação** (o número perdeu precisão no double)", "GET /pedidos/9007199254740992 → 200 OK · **another station's order** (the number lost precision in the double)"), False)])],
     {"preco": "centavos", "data": "iso", "id": "string"},
     L("Três decisões, três classes de erro. **Inteiros na unidade menor da moeda** (centavos, no real) fazem a conta exata (string decimal como \"19.90\" também serve, com a moeda num campo próprio). **RFC 3339 com fuso** dá um instante único no mundo inteiro; sem fuso, cada biblioteca chuta. **Id em string** não passa pelo double do JavaScript, onde inteiros acima de 2⁵³ − 1 perdem precisão. É por isso que APIs grandes mandam ids grandes como string.", "Three decisions, three classes of bug. **Integers in the currency's minor unit** (cents, for the real) make the arithmetic exact (a decimal string like \"19.90\" works too, with the currency in its own field). **RFC 3339 with an offset** gives one unique instant worldwide; with no offset, every library guesses. **A string id** never goes through JavaScript's double, where integers above 2⁵³ − 1 lose precision. That's why large APIs send big ids as strings."),
     [L("Para cada teste, que tipo de dado a biblioteca do cliente usa por baixo?", "For each test, what data type does the client library use underneath?"), L("Float erra centavos; data sem fuso vira horário local; inteiro grande vira double.", "Floats get cents wrong; a date with no offset becomes local time; a big integer becomes a double.")])],
  escolha(L("Hoje os pedidos têm ids sequenciais (`/pedidos/4512`, `/pedidos/4513`...). Uma colônia concorrente cria um pedido por dia e descobre quantos pedidos a Atlas recebe. O que resolve esse vazamento?", "Today orders have sequential ids (`/pedidos/4512`, `/pedidos/4513`...). A rival colony creates one order a day and works out how many orders Atlas receives. What fixes this leak?"),
     [(L("Ids opacos e aleatórios, como \"ped_7Kq2xW9\"", "Opaque random ids, such as \"ped_7Kq2xW9\""), True, L("Isso. Um id sem ordem nem contagem não revela volume, e tentar adivinhar ids vizinhos deixa de funcionar.", "Right. An id with no order or count reveals no volume, and guessing neighbouring ids stops working.")),
      (L("Somar 1.000.000 a todos os ids sequenciais", "Add 1,000,000 to every sequential id"), False, L("A diferença entre dois ids continua sendo o número de pedidos no intervalo.", "The difference between two ids is still the number of orders in between.")),
      (L("Esconder o id e usar a data como chave", "Hide the id and use the date as the key"), False, L("Dois pedidos no mesmo instante colidem, e a data também é previsível.", "Two orders at the same instant collide, and the date is predictable too."))],
     L("Id sequencial exposto vaza volume de negócio e convida a enumerar. Um id **opaco** (aleatório, com prefixo de tipo, em string) não revela nada. Atenção: o id opaco não substitui a checagem de permissão em cada pedido. Isso é o mundo 5.", "An exposed sequential id leaks business volume and invites enumeration. An **opaque** id (random, with a type prefix, as a string) reveals nothing. Note: an opaque id doesn't replace the permission check on every request. That's world 5."),
     [L("O que a diferença entre dois ids sequenciais conta?", "What does the difference between two sequential ids count?"), L("Precisa de um id que não tenha ordem.", "You need an id with no order.")]),
  L("A **rota nomeia o recurso**, o método diz a ação, e cada campo JSON tem **um tipo e um significado só**: data com fuso, dinheiro sem float, id em string.", "The **path names the resource**, the method says the action, and every JSON field has **one type and one meaning**: dates with an offset, money without floats, ids as strings."),
  [escolha(L("Qual é o melhor formato para `criado_em` numa API usada no mundo todo?", "What is the best format for `criado_em` in an API used worldwide?"),
     [(L('"2026-03-14 09:30"', '"2026-03-14 09:30"'), False, L("Sem fuso, o instante é ambíguo.", "With no offset, the instant is ambiguous.")),
      (L('"2026-03-14T12:30:00Z"', '"2026-03-14T12:30:00Z"'), True, L("Isso: RFC 3339, com fuso (Z = UTC).", "Right: RFC 3339, with an offset (Z = UTC).")),
      (L('"14 mar 2026, 9h30 BRT"', '"14 Mar 2026, 9:30 BRT"'), False, L("Texto para pessoas, e siglas de fuso são ambíguas.", "Text for humans, and time zone abbreviations are ambiguous."))],
     L("Instante = RFC 3339 com fuso.", "Instant = RFC 3339 with an offset."),
     [L("Qual deles diz o fuso sem ambiguidade?", "Which one states the offset unambiguously?"), L("Z quer dizer UTC.", "Z means UTC.")]),
   escolha(L("Qual rota tem cheiro de RPC?", "Which route smells of RPC?"),
     [(L("POST /pedidos/4512/aprovacao", "POST /pedidos/4512/aprovacao"), False, L("É um sub-recurso: um substantivo.", "It's a sub-resource: a noun.")),
      (L("GET /lotes/9", "GET /lotes/9"), False, L("Recurso pelo id, com método de leitura.", "A resource by id, with a read method.")),
      (L("POST /aprovarPedido", "POST /aprovarPedido"), True, L("Isso: verbo na URL.", "Right: a verb in the URL."))],
     L("Verbo na URL é cheiro.", "A verb in the URL is a smell."),
     [L("Procure o verbo.", "Look for the verb."), L("aprovar é uma ação.", "aprovar is an action.")])],
  resumo=L("Rotas com verbos e um JSON ambíguo fizeram parceiros errarem horário e preço.", "Verb-filled routes and ambiguous JSON made partners get times and prices wrong.")))

M.append(missao("m02b", 2, L("O contrato é um acordo", "The contract is an agreement"), "ada",
  L("Às 03:10 de quinta, o aplicativo da Estação Sul parou de mostrar pedidos. Na véspera, a equipe do estoque tinha renomeado `qtd` para `quantidade` (\"ficou mais claro\") e criado o status `devolvido`. Nos testes da colônia, tudo passou. Na mesma semana, uma estação mandou `PUT /clientes/ana` só com o telefone novo, e o endereço da Ana sumiu.",
    "At 03:10 on Thursday, South Station's app stopped showing orders. The day before, the stock team had renamed `qtd` to `quantidade` (\"it's clearer\") and added a `devolvido` status. In the colony's own tests, everything passed. That same week, a station sent `PUT /clientes/ana` with just the new phone number, and Ana's address vanished."),
  L("Um **contrato** (em geral um documento **OpenAPI**) é o acordo entre quem serve e quem consome: rotas, métodos, esquemas de pedido e resposta, códigos de status, erros. Ele vale mais pelo que **promete não mudar** do que pelo que descreve. **PUT** troca o recurso inteiro pela representação enviada; **PATCH** aplica uma mudança parcial, e o formato do patch tem que ser explícito, como **JSON Merge Patch** (RFC 7396, `application/merge-patch+json`), em que campo ausente fica como está e **null apaga o campo**. Uma mudança é **compatível** quando todo cliente que segue o contrato continua funcionando; renomear, remover, mudar tipo ou apertar validação é **incompatível**. O contrato pode virar teste automático que falha antes do deploy.",
    "A **contract** (usually an **OpenAPI** document) is the agreement between whoever serves and whoever consumes: routes, methods, request and response schemas, status codes, errors. It's worth more for what it **promises not to change** than for what it describes. **PUT** replaces the whole resource with the representation sent; **PATCH** applies a partial change, and the patch format must be explicit, such as **JSON Merge Patch** (RFC 7396, `application/merge-patch+json`), where an absent field stays as it is and **null deletes the field**. A change is **compatible** when every client that follows the contract keeps working; renaming, removing, changing a type or tightening validation is **breaking**. The contract can become an automated test that fails before deploy."),
  [termo(L("OpenAPI", "OpenAPI"), L("Formato padrão para descrever uma API HTTP: rotas, esquemas, respostas e erros.", "Standard format for describing an HTTP API: routes, schemas, responses and errors.")),
   termo(L("JSON Merge Patch", "JSON Merge Patch"), L("RFC 7396: um JSON parcial que é mesclado no recurso; null remove o campo.", "RFC 7396: a partial JSON merged into the resource; null removes the field.")),
   termo(L("Mudança incompatível", "Breaking change"), L("Alteração que faz falhar um cliente que seguia o contrato.", "A change that makes a client that followed the contract fail.")),
   termo(L("Leitor tolerante", "Tolerant reader"), L("Cliente que ignora campos desconhecidos e trata valores novos sem quebrar.", "A client that ignores unknown fields and handles new values without breaking."))],
  [escolha(L("A equipe do estoque diz que \"o OpenAPI é só documentação, a verdade está no código\". Por que isso causou o incidente das 03:10?", "The stock team says \"OpenAPI is just documentation, the truth is in the code\". Why did that cause the 03:10 incident?"),
     [(L("Porque o OpenAPI estava escrito em YAML, e não em JSON", "Because the OpenAPI was written in YAML, not JSON"), False, L("Os dois formatos são válidos para OpenAPI. O problema é tratar o contrato como opcional.", "Both formats are valid for OpenAPI. The problem is treating the contract as optional.")),
      (L("Porque o código mudou e ninguém conferiu contra a promessa feita aos clientes", "Because the code changed and nobody checked it against the promise made to clients"), True, L("Isso. As estações programaram contra o contrato. Se nada compara código e contrato, uma mudança incompatível passa despercebida.", "Right. The stations coded against the contract. If nothing compares code with contract, a breaking change slips through.")),
      (L("Porque o aplicativo deveria ler o código-fonte do estoque", "Because the app should read the stock service's source code"), False, L("Cliente nenhum lê o código do servidor; é para isso que existe o contrato.", "No client reads the server's code; that's what the contract is for."))],
     L("Para quem consome, **o contrato é a API**. A verdade do código só importa se ela continua cumprindo o que foi prometido. Por isso o contrato precisa ser conferido de forma automática: o código gera respostas que batem com o esquema, e cada mudança no esquema é comparada com a versão publicada.", "For consumers, **the contract is the API**. The code's truth only matters if it keeps the promises made. That's why the contract must be checked automatically: the code produces responses matching the schema, and every schema change is compared with the published version."),
     [L("Contra o que as estações escreveram o código delas?", "What did the stations write their code against?"), L("Se ninguém compara código e contrato, quem percebe a diferença?", "If nobody compares code and contract, who notices the difference?")]),
   escolha(L("A Estação Leste mandou isto para trocar o telefone da Ana. O endereço sumiu. O que aconteceu?", "East Station sent this to change Ana's phone number. The address vanished. What happened?"),
     [(L("Um bug: o PUT deveria mesclar só os campos enviados", "A bug: PUT should only merge the fields that were sent"), False, L("PUT não mescla. Ele substitui o recurso pela representação enviada; quem quer mudança parcial usa PATCH.", "PUT doesn't merge. It replaces the resource with the representation sent; partial changes use PATCH.")),
      (L("PUT trocou o recurso inteiro pelo corpo enviado", "PUT replaced the whole resource with the body sent"), True, L("Isso. O servidor fez o que o PUT promete: o estado novo é exatamente o corpo. Sem endereço no corpo, sem endereço no recurso.", "Right. The server did what PUT promises: the new state is exactly the body. No address in the body, no address in the resource.")),
      (L("O servidor deveria ter recusado com 409", "The server should have rejected it with 409"), False, L("Não há conflito com o estado atual; o pedido foi atendido como PUT.", "There's no conflict with the current state; the request was handled as a PUT."))],
     L("**PUT = substituir.** O cliente manda a representação completa, e o que faltar é removido ou volta ao padrão. É idempotente justamente por isso. Para mudar só o telefone, o certo é `PATCH` com um formato de patch definido. Se o esquema exige o endereço, o servidor pode recusar o PUT incompleto com 422, o que teria evitado a perda.", "**PUT = replace.** The client sends the full representation, and whatever is missing is removed or reset to the default. That's exactly why it's idempotent. To change just the phone number, the right call is `PATCH` with a defined patch format. If the schema requires the address, the server can reject the incomplete PUT with 422, which would have prevented the loss."),
     [L("O que o PUT promete fazer com o corpo?", "What does PUT promise to do with the body?"), L("Substituir não é o mesmo que mesclar.", "Replacing isn't the same as merging.")],
     contexto=troca(L("Pedido da Estação Leste", "East Station's request"), 'PUT /clientes/ana HTTP/1.1\nContent-Type: application/json\n\n{"telefone":"+55 11 98888-0000"}\n\nHTTP/1.1 200 OK\n{"id":"cli_ana","telefone":"+55 11 98888-0000"}')),
   escolha(L("Aplique este JSON Merge Patch (RFC 7396) ao cliente. Qual é o resultado?", "Apply this JSON Merge Patch (RFC 7396) to the customer. What is the result?"),
     [(L('{"nome":"Ana","endereco":{"rua":"Folha 1","cep":"02000-000"},"tags":["sul"]}', '{"nome":"Ana","endereco":{"rua":"Folha 1","cep":"02000-000"},"tags":["sul"]}'), True, L("Isso. null apagou o apelido, o objeto endereco foi mesclado (rua ficou) e a lista tags foi trocada inteira.", "Right. null deleted the nickname, the endereco object was merged (rua stayed) and the tags list was replaced wholesale.")),
      (L('{"nome":"Ana","apelido":null,"endereco":{"rua":"Folha 1","cep":"02000-000"},"tags":["sul"]}', '{"nome":"Ana","apelido":null,"endereco":{"rua":"Folha 1","cep":"02000-000"},"tags":["sul"]}'), False, L("No Merge Patch, null não é gravado: ele remove o campo.", "In Merge Patch, null isn't stored: it removes the field.")),
      (L('{"nome":"Ana","endereco":{"cep":"02000-000"},"tags":["vip","sul"]}', '{"nome":"Ana","endereco":{"cep":"02000-000"},"tags":["vip","sul"]}'), False, L("Ao contrário: objetos são mesclados (rua fica) e listas são substituídas, não somadas.", "The other way round: objects are merged (rua stays) and lists are replaced, not combined."))],
     L("Três regras da RFC 7396: **campo ausente não muda**; **null remove**; **objeto é mesclado recursivamente**, mas **lista é trocada inteira** (não dá para remover um item só). Por isso, para mexer em um item de uma lista longa, um sub-recurso (`/clientes/ana/tags/vip`) costuma ser melhor.", "Three rules from RFC 7396: **an absent field doesn't change**; **null removes**; **objects are merged recursively**, but **lists are replaced wholesale** (you can't remove a single item). That's why, to change one item in a long list, a sub-resource (`/clientes/ana/tags/vip`) is often better."),
     [L("Trate cada campo do patch: null, objeto e lista seguem regras diferentes.", "Handle each field in the patch: null, object and list follow different rules."), L("O apelido some; a rua continua; tags vira exatamente [\"sul\"].", "The nickname disappears; rua stays; tags becomes exactly [\"sul\"].")],
     contexto=troca(L("Recurso atual e patch", "Current resource and patch"), 'GET /clientes/ana\n{"nome":"Ana","apelido":"Aninha","endereco":{"rua":"Folha 1","cep":"01000-000"},"tags":["vip","sul"]}\n\nPATCH /clientes/ana\nContent-Type: application/merge-patch+json\n{"apelido":null,"endereco":{"cep":"02000-000"},"tags":["sul"]}')),
   escolha(L("No recurso `entrega`, o campo `janela` aceita null com um significado de negócio: \"entregar a qualquer hora\". Com Merge Patch, a estação não consegue gravar esse null. Qual saída é correta?", "On the `entrega` resource, the `janela` field accepts null with a business meaning: \"deliver at any time\". With Merge Patch, the station can't store that null. Which way out is correct?"),
     [(L("Tratar null como \"apagar\" e também como \"qualquer hora\"", "Treat null as both \"delete\" and \"any time\""), False, L("Agora null tem dois significados no mesmo campo, e cada cliente vai entender um.", "Now null has two meanings in the same field, and each client will read one of them.")),
      (L("Aceitar \"null\" como string, entre aspas", "Accept \"null\" as a string, in quotes"), False, L("Mistura tipos e cria um valor mágico que ninguém espera no esquema.", "It mixes types and creates a magic value nobody expects in the schema.")),
      (L("Usar um valor explícito, como \"qualquer\"", "Use an explicit value, such as \"qualquer\""), True, L("Isso. Um valor próprio tira o significado de negócio do null, que fica livre para a regra do Merge Patch.", "Right. A dedicated value takes the business meaning away from null, leaving null free for the Merge Patch rule."))],
     L("Esse é o **problema do null** do Merge Patch: null já quer dizer \"remova\", então não dá para gravar null como valor. Saídas: não dar significado de negócio ao null (use um valor explícito), ou aceitar **JSON Patch** (RFC 6902, `application/json-patch+json`), que tem operações explícitas como `{\"op\":\"replace\",\"path\":\"/janela\",\"value\":null}`.", "This is Merge Patch's **null problem**: null already means \"remove\", so you can't store null as a value. Ways out: don't give null a business meaning (use an explicit value), or accept **JSON Patch** (RFC 6902, `application/json-patch+json`), which has explicit operations such as `{\"op\":\"replace\",\"path\":\"/janela\",\"value\":null}`."),
     [L("No Merge Patch, o que null já significa?", "In Merge Patch, what does null already mean?"), L("Se null está ocupado, o significado de negócio precisa de outro valor.", "If null is taken, the business meaning needs another value.")]),
   classificar(L("A equipe do estoque planeja estas mudanças para a próxima versão. Do ponto de vista de um cliente que segue o contrato atual, quais são seguras?", "The stock team plans these changes for the next release. From the point of view of a client following the current contract, which are safe?"),
     [("comp", L("Compatível", "Compatible")), ("incomp", L("Incompatível", "Breaking"))],
     [(L("Acrescentar o campo opcional peso_gramas na resposta", "Add an optional peso_gramas field to the response"), "comp"),
      (L("Criar a rota nova GET /lotes/{id}", "Create a new GET /lotes/{id} route"), "comp"),
      (L("Aceitar um filtro opcional ?status= na listagem", "Accept an optional ?status= filter on the list"), "comp"),
      (L("Renomear qtd para quantidade", "Rename qtd to quantidade"), "incomp"),
      (L("Tornar obrigatório o campo observacao no pedido", "Make the observacao field required on requests"), "incomp"),
      (L("Mudar id de número para string", "Change id from number to string"), "incomp"),
      (L("Reduzir o tamanho máximo de nome de 200 para 50", "Cut the maximum name length from 200 to 50"), "incomp")],
     L("Regra do cliente: **acrescentar algo opcional** é compatível; **tirar, renomear, mudar tipo, exigir mais ou aceitar menos** é incompatível. Acrescentar campo na resposta só é seguro se os clientes forem leitores tolerantes, e isso também deve estar escrito no contrato.", "The client's rule: **adding something optional** is compatible; **removing, renaming, changing a type, demanding more or accepting less** is breaking. Adding a response field is only safe if clients are tolerant readers, and that should be written in the contract too."),
     [L("Para cada mudança, pense num cliente que escreveu o código ontem.", "For each change, picture a client who wrote their code yesterday."), L("Pedido que era válido ontem continua válido hoje? Campo que existia continua lá?", "Is a request that was valid yesterday still valid today? Is a field that existed still there?")]),
   escolha(L("Qual teste teria barrado a renomeação de `qtd` antes do deploy?", "Which test would have blocked the `qtd` rename before deploy?"),
     [(L("Teste unitário do handler, com o banco simulado", "A unit test of the handler, with a mocked database"), False, L("O teste foi atualizado junto com o código e passou. Ele confere o código contra ele mesmo.", "The test was updated along with the code and passed. It checks the code against itself.")),
      (L("Teste de carga com 2.000 pedidos por segundo", "A load test at 2,000 requests per second"), False, L("Mede desempenho, não forma da resposta. O campo novo passaria rapidinho.", "It measures performance, not response shape. The new field would pass quickly.")),
      (L("Teste de contrato contra o OpenAPI publicado", "A contract test against the published OpenAPI"), True, L("Isso. Validar respostas reais contra o esquema publicado, e comparar o esquema novo com o antigo no CI, acusa campo obrigatório removido.", "Right. Validating real responses against the published schema, and diffing the new schema against the old in CI, flags a removed required field."))],
     L("O contrato **gera testes**: cada resposta da suíte é validada contra o esquema publicado, e uma ferramenta de diff de OpenAPI marca mudanças incompatíveis no pull request. Contratos guiados pelo consumidor (como Pact) vão além: cada cliente registra o que usa, e o servidor roda esses testes antes de publicar.", "The contract **generates tests**: every response in the suite is validated against the published schema, and an OpenAPI diff tool flags breaking changes in the pull request. Consumer-driven contracts (such as Pact) go further: each client records what it uses, and the server runs those tests before shipping."),
     [L("Qual teste compara o código com a promessa, e não com ele mesmo?", "Which test compares the code with the promise, not with itself?"), L("O teste precisa conhecer o esquema publicado.", "The test needs to know the published schema.")]),
   bancada(L("Configure o PATCH de clientes para que a Estação Leste mude só o que pediu, sem deixar o recurso inválido.", "Configure the customers' PATCH so East Station changes only what it asked for, without leaving the resource invalid."),
     [("modo", L("Como aplicar o corpo", "How to apply the body"), [("substituir", L("substituir o recurso pelo corpo", "replace the resource with the body")), ("mesclar", L("mesclar (JSON Merge Patch)", "merge (JSON Merge Patch)"))]),
      ("nulo", L("Campo com null no patch", "Field set to null in the patch"), [("ignorar", L("ignorar o campo", "ignore the field")), ("gravar", L("gravar null no campo", "store null in the field")), ("remover", L("remover o campo", "remove the field"))]),
      ("validar", L("Depois de aplicar", "After applying"), [("nao", L("salvar direto", "save straight away")), ("validar", L("validar o recurso final contra o esquema", "validate the final resource against the schema"))])],
     {"modo": "substituir", "nulo": "ignorar", "validar": "nao"},
     [teste(L("Trocar só o telefone", "Change only the phone"), 'PATCH /clientes/ana\nContent-Type: application/merge-patch+json\n\n{"telefone":"+55 11 98888-0000"}',
        [caso({"modo": "mesclar"}, "200 OK\n{\"nome\":\"Ana\",\"telefone\":\"+55 11 98888-0000\",\"endereco\":{\"rua\":\"Folha 1\"},\"apelido\":\"Aninha\"}", True),
         caso({"validar": "validar"}, L("422 Unprocessable Content · faltam nome e endereco (o corpo foi tratado como recurso inteiro)", "422 Unprocessable Content · nome and endereco missing (the body was treated as the whole resource)"), False),
         caso({}, L("200 OK · {\"telefone\":\"+55 11 98888-0000\"} · nome, endereço e apelido sumiram de novo", "200 OK · {\"telefone\":\"+55 11 98888-0000\"} · name, address and nickname vanished again"), False)]),
      teste(L("Tirar o apelido", "Remove the nickname"), 'PATCH /clientes/ana\nContent-Type: application/merge-patch+json\n\n{"apelido":null}',
        [caso({"modo": "mesclar", "nulo": "remover"}, "200 OK\n{\"nome\":\"Ana\",\"telefone\":\"+55 11 98888-0000\",\"endereco\":{\"rua\":\"Folha 1\"}}", True),
         caso({"modo": "mesclar", "nulo": "gravar"}, L("200 OK · \"apelido\": null gravado; a tela mostra \"Olá, null\"", "200 OK · \"apelido\": null stored; the screen shows \"Hello, null\""), False),
         caso({"modo": "mesclar"}, L("200 OK · \"apelido\": \"Aninha\" continua lá; o pedido foi ignorado sem aviso", "200 OK · \"apelido\": \"Aninha\" is still there; the request was silently ignored"), False),
         caso({}, L("200 OK · {\"apelido\":null} · o cliente inteiro virou um campo nulo", "200 OK · {\"apelido\":null} · the whole customer became one null field"), False)]),
      teste(L("Apagar o nome, que é obrigatório", "Delete the name, which is required"), 'PATCH /clientes/ana\nContent-Type: application/merge-patch+json\n\n{"nome":null}',
        [caso({"modo": "mesclar", "nulo": ["remover", "gravar"], "validar": "validar"}, "422 Unprocessable Content\nContent-Type: application/problem+json\n{\"errors\":[{\"pointer\":\"#/nome\",\"detail\":\"campo obrigatório\"}]}", True),
         caso({"modo": "mesclar", "nulo": "ignorar"}, L("200 OK · o nome continua \"Ana\", mas a estação acha que apagou (o pedido foi ignorado sem erro)", "200 OK · the name is still \"Ana\", but the station thinks it was deleted (the request was ignored with no error)"), False),
         caso({"modo": "mesclar"}, L("200 OK · cliente sem nome salvo; a nota fiscal das 18:00 falha", "200 OK · customer saved with no name; the 18:00 invoice run fails"), False),
         caso({}, L("200 OK · {\"nome\":null} · cliente reduzido a nada", "200 OK · {\"nome\":null} · customer reduced to nothing"), False)])],
     {"modo": "mesclar", "nulo": "remover", "validar": "validar"},
     L("Com `application/merge-patch+json`, o servidor **mescla** (campo ausente fica), **null remove** o campo e, por fim, **valida o recurso resultante** contra o mesmo esquema do PUT: um patch pode ser bem formado e mesmo assim deixar o recurso inválido. Ignorar o null em silêncio é o pior caso: o cliente acha que funcionou.", "With `application/merge-patch+json`, the server **merges** (absent fields stay), **null removes** the field and, finally, **validates the resulting resource** against the same schema as PUT: a patch can be well formed and still leave the resource invalid. Silently ignoring the null is the worst case: the client thinks it worked."),
     [L("O que a RFC 7396 diz sobre campo ausente e sobre null?", "What does RFC 7396 say about absent fields and about null?"), L("Mesmo mesclando certo, o resultado pode ficar sem um campo obrigatório. Quem confere?", "Even with a correct merge, the result may lack a required field. Who checks?")])],
  escolha(L("A colônia vai criar o status `devolvido`. O contrato atual lista `recebido`, `separado` e `entregue`, e o app da Estação Sul faz um switch que lança erro em valor desconhecido. Qual plano evita uma nova madrugada como a das 03:10?", "The colony will add a `devolvido` status. The current contract lists `recebido`, `separado` and `entregue`, and South Station's app has a switch that throws on an unknown value. Which plan avoids another 03:10 night?"),
     [(L("Publicar logo: acrescentar valor é sempre compatível", "Ship it now: adding a value is always compatible"), False, L("Para quem lê a resposta, um valor novo num enum é incompatível se o cliente não tratar desconhecidos. Foi isso que quebrou às 03:10.", "For whoever reads the response, a new enum value is breaking if the client doesn't handle unknowns. That's what broke at 03:10.")),
      (L("Avisar antes, exigir leitura tolerante e só então publicar", "Announce first, require tolerant reading and only then ship"), True, L("Isso. O contrato passa a dizer que a lista pode crescer, os clientes ganham prazo para tratar \"desconhecido\", e o valor sai depois.", "Right. The contract now says the list can grow, clients get time to handle \"unknown\", and the value ships afterwards.")),
      (L("Esconder devolvido como entregue nas respostas", "Report devolvido as entregue in responses"), False, L("Mente para o cliente: a estação vai cobrar por um pedido que voltou.", "It lies to the client: the station will bill for an order that came back."))],
     L("Enum em resposta é armadilha: acrescentar valor **parece** compatível, mas quebra cliente que trata a lista como fechada. Boa prática: documentar desde o início que enums podem ganhar valores, pedir que clientes tratem valor desconhecido de forma segura e anunciar valores novos com prazo.", "An enum in a response is a trap: adding a value **looks** compatible, but it breaks any client that treats the list as closed. Good practice: document from day one that enums may gain values, ask clients to handle unknown values safely and announce new values with notice."),
     [L("O que o switch da Estação Sul faz com um valor que ele não conhece?", "What does South Station's switch do with a value it doesn't know?"), L("Mudança compatível depende do que o cliente foi autorizado a supor.", "Compatibility depends on what the client was allowed to assume.")]),
  L("O **contrato é a API** para quem consome: PUT substitui, PATCH declara o formato, e toda mudança passa pelo teste \"o cliente de ontem continua funcionando?\".", "For consumers, **the contract is the API**: PUT replaces, PATCH declares its format, and every change goes through the test \"does yesterday's client still work?\"."),
  [escolha(L("No JSON Merge Patch, o que `{\"apelido\": null}` faz?", "In JSON Merge Patch, what does `{\"apelido\": null}` do?"),
     [(L("Grava null no apelido", "Stores null in apelido"), False, L("Merge Patch não grava null.", "Merge Patch doesn't store null.")),
      (L("Remove o campo apelido", "Removes the apelido field"), True, L("Isso.", "Right.")),
      (L("Não muda nada no recurso", "Changes nothing in the resource"), False, L("Quem não muda nada é o campo ausente.", "It's the absent field that changes nothing."))],
     L("Merge Patch: null remove, ausente mantém.", "Merge Patch: null removes, absent keeps."),
     [L("Ausente e null são diferentes aqui.", "Absent and null differ here."), L("null tem um papel especial.", "null has a special role.")]),
   escolha(L("Qual mudança é incompatível para os clientes?", "Which change breaks clients?"),
     [(L("Novo campo opcional na resposta", "A new optional response field"), False, L("Compatível para leitores tolerantes.", "Compatible for tolerant readers.")),
      (L("Nova rota GET /lotes", "A new GET /lotes route"), False, L("Ninguém dependia dela.", "Nobody depended on it.")),
      (L("Campo opcional do pedido vira obrigatório", "An optional request field becomes required"), True, L("Isso: pedidos válidos ontem passam a falhar.", "Right: requests valid yesterday start failing."))],
     L("Exigir mais do cliente é incompatível.", "Demanding more from the client is breaking."),
     [L("O pedido de ontem ainda passa?", "Does yesterday's request still pass?"), L("Procure a que aperta uma regra.", "Find the one that tightens a rule.")])],
  resumo=L("Uma renomeação \"inofensiva\" derrubou um cliente, e um PUT parcial apagou um endereço.", "A \"harmless\" rename took a client down, and a partial PUT wiped an address.")))

_ana = {"id": "cli_ana", "nome": "Ana", "telefone": "+55 11 97777-0000", "apelido": "Aninha", "credito": "19.90", "criado_ms": 1773491400000,
        "senha_hash": "$2b$12$Qe8vZ1x", "_versao": 7}
_clientes_oficina = {
  "cli_ana": _ana,
  "cli_bia": {"id": "cli_bia", "nome": "Bia", "telefone": "+55 21 96666-0000", "credito": "0.29", "criado_ms": 1785662100000, "senha_hash": "$2b$12$Lk3", "_versao": 2},
  "cli_caio": {"id": "cli_caio", "nome": "Caio", "telefone": None, "apelido": "Caio da Leste", "credito": "7.5", "criado_ms": 1764525900000, "senha_hash": "$2b$12$Zp0", "_versao": 1},
  "cli_duda": {"id": "cli_duda", "nome": "Duda", "telefone": "+351 21 000 0000", "credito": "1250", "criado_ms": 1764525900000, "senha_hash": "$2b$12$Rr4", "_versao": 3},
}
_config_sul = {"janela": {"inicio": "08:00", "fim": "18:00"}, "avisos": {"email": "sul@atlas", "sms": "+55 11 95555-0000"},
               "itens_favoritos": ["semente", "folha"], "fuso": "America/Sao_Paulo"}

M.append(missao("m02c", 2, L("O contrato em código", "The contract in code"), "tico",
  L("Segunda, 09:20. O Tico ficou com o `GET` e o `PATCH` de `/clientes/{id}`. O registro no jardim de fungo não tem a cara do contrato: o crédito está guardado como texto decimal (`\"credito\": \"19.90\"`), a criação como milissegundos (`\"criado_ms\": 1773491400000`), e há campos que nenhum cliente pode ver, como `senha_hash` e `_versao`. O OpenAPI publicado promete outra coisa: `credito_centavos` inteiro, `criado_em` em RFC 3339, `apelido` sempre presente (string ou null). A Ada avisa: \"Quem traduz o registro para o contrato é o seu código. Se ele vazar um campo ou errar um centavo, o contrato mentiu.\"",
    "Monday, 09:20. Tico has the `GET` and `PATCH` for `/clientes/{id}`. The record in the fungus garden doesn't look like the contract: the credit is stored as decimal text (`\"credito\": \"19.90\"`), the creation time as milliseconds (`\"criado_ms\": 1773491400000`), and there are fields no client may see, such as `senha_hash` and `_versao`. The published OpenAPI promises something else: an integer `credito_centavos`, `criado_em` in RFC 3339, `apelido` always present (string or null). Ada warns: \"Your code is what translates the record into the contract. If it leaks a field or gets a cent wrong, the contract has lied.\""),
  L("A **representação** é uma tradução explícita do registro interno para o formato do contrato, campo por campo. Nunca se devolve o objeto guardado: ele tem campos internos e tipos que o contrato não promete. Dinheiro vira **inteiro em centavos** sem passar por float (`Number(\"0.29\") * 100` dá 28.999999999999996); data vira **RFC 3339** (`toISOString()` já dá UTC com `Z`); campo opcional aparece como **null**, não some. No **PATCH** com `application/merge-patch+json` (RFC 7396), ausente mantém, null remove, objeto aninhado é mesclado e lista é trocada inteira. O servidor aplica o patch **numa cópia**, valida o resultado e só então grava; patch inválido não pode deixar o recurso pela metade.",
    "The **representation** is an explicit translation from the internal record into the contract's format, field by field. You never return the stored object: it has internal fields and types the contract doesn't promise. Money becomes an **integer in cents** without going through a float (`Number(\"0.29\") * 100` gives 28.999999999999996); dates become **RFC 3339** (`toISOString()` already gives UTC with `Z`); an optional field appears as **null** rather than disappearing. In a **PATCH** with `application/merge-patch+json` (RFC 7396), absent keeps, null removes, nested objects are merged and lists are replaced whole. The server applies the patch **to a copy**, validates the result and only then stores it; an invalid patch must not leave the resource half-changed."),
  [termo(L("Representação", "Representation"), L("O formato do contrato, montado campo a campo a partir do registro interno.", "The contract's format, built field by field from the internal record.")),
   termo(L("Somente leitura", "Read-only"), L("Campo que aparece na resposta, mas que o cliente não pode mudar (readOnly no OpenAPI), como id e credito_centavos.", "A field that appears in responses but the client can't change (readOnly in OpenAPI), such as id and credito_centavos.")),
   termo(L("Accept-Patch", "Accept-Patch"), L("Cabeçalho da RFC 5789 que lista os formatos de patch que o recurso aceita.", "RFC 5789 header listing the patch formats the resource accepts."))],
  [numero(L("A primeira versão do Tico convertia o crédito com `parseInt(Number(c.credito) * 100)`. A Bia tem `\"credito\": \"0.29\"`. Quantos centavos aparecem em `credito_centavos`?", "Tico's first version converted the credit with `parseInt(Number(c.credito) * 100)`. Bia has `\"credito\": \"0.29\"`. How many cents show up in `credito_centavos`?"),
     28, L("0,29 não tem representação binária exata: `Number(\"0.29\") * 100` dá 28.999999999999996, e o `parseInt` corta para **28**. Um centavo some da Bia sem nenhum erro no log. Conversão de texto decimal para centavos se faz com inteiros: separe reais e centavos na string e some `reais * 100 + centavos`.", "0.29 has no exact binary representation: `Number(\"0.29\") * 100` gives 28.999999999999996, and `parseInt` truncates it to **28**. Bia loses a cent with no error in any log. Converting decimal text to cents is done with integers: split reais and cents in the string and add `reais * 100 + cents`."),
     [L("Faça a conta como o JavaScript faz: 0,29 em float vezes 100 dá exatamente 29?", "Do the sum the way JavaScript does: does 0.29 as a float times 100 give exactly 29?"), L("Dá 28,999…; o parseInt descarta tudo depois da vírgula.", "It gives 28.999…; parseInt throws away everything after the decimal point.")],
     tolerancia=0, unidade=L("centavos", "cents"), dica_erro=L("Não é 29: o float fica um pouco abaixo, e parseInt corta, não arredonda.", "It's not 29: the float lands slightly below, and parseInt truncates rather than rounds.")),
   oficina(L("Escreva `GET /clientes/{id}`. O registro está em `ctx.dados.clientes[id]`. Devolva **200** com exatamente os campos do contrato: `id`, `nome`, `telefone` e `apelido` (null quando não houver), `credito_centavos` (inteiro, convertido de `credito` sem float) e `criado_em` (`new Date(criado_ms).toISOString()`). Nada de `senha_hash`, `_versao`, `credito` ou `criado_ms`. Cliente que não existe: **404**.",
       "Write `GET /clientes/{id}`. The record is in `ctx.dados.clientes[id]`. Return **200** with exactly the contract's fields: `id`, `nome`, `telefone` and `apelido` (null when there isn't one), `credito_centavos` (an integer, converted from `credito` without a float) and `criado_em` (`new Date(criado_ms).toISOString()`). No `senha_hash`, `_versao`, `credito` or `criado_ms`. A customer that doesn't exist: **404**."),
     r'''function tratar(pedido, ctx) {
  const id = pedido.caminho.split("/")[2];
  const c = ctx.dados.clientes[id];
  if (!c) return { status: 404, cabecalhos: { "Content-Type": "application/problem+json" }, corpo: { title: "Cliente não encontrado", status: 404 } };
  // TODO: montar a representação do contrato em vez de devolver o registro
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: c };
}
''',
     [{"nome": L("Ana: centavos, RFC 3339 e nenhum campo interno", "Ana: cents, RFC 3339 and no internal fields"), "dados": {"clientes": _clientes_oficina},
       "passos": [passo({"metodo": "GET", "rota": "/clientes/cli_ana"}, {"status": 200, "campos": {"id": "cli_ana", "nome": "Ana", "apelido": "Aninha", "credito_centavos": 1990, "criado_em": "2026-03-14T12:30:00.000Z"},
                        "naoTem": ["senha_hash", "_versao", "credito", "criado_ms"]})]},
      {"nome": L("0,29 vira 29 centavos, e apelido ausente vira null", "0.29 becomes 29 cents, and a missing nickname becomes null"), "dados": {"clientes": _clientes_oficina},
       "passos": [passo({"metodo": "GET", "rota": "/clientes/cli_bia"}, {"status": 200, "campos": {"credito_centavos": 29, "apelido": None, "criado_em": "2026-08-02T09:15:00.000Z"}})]},
      {"nome": L("Crédito com uma casa ou nenhuma", "Credit with one decimal place or none"), "dados": {"clientes": _clientes_oficina},
       "passos": [passo({"metodo": "GET", "rota": "/clientes/cli_caio"}, {"status": 200, "campos": {"credito_centavos": 750, "telefone": None}}),
                  passo({"metodo": "GET", "rota": "/clientes/cli_duda"}, {"status": 200, "campos": {"credito_centavos": 125000, "apelido": None}})]},
      {"nome": L("Cliente que não existe: 404", "A customer that doesn't exist: 404"), "dados": {"clientes": _clientes_oficina},
       "passos": [passo({"metodo": "GET", "rota": "/clientes/cli_zeca"}, {"status": 404})]}],
     r'''// "19.90" → 1990, "0.29" → 29, "7.5" → 750, "1250" → 125000, sem passar por float
function centavos(decimal) {
  const [reais, fracao = ""] = decimal.split(".");
  return Number(reais) * 100 + Number((fracao + "00").slice(0, 2));
}

// Allowlist de saída: só o que o contrato promete, com os tipos do contrato.
function representar(c) {
  return {
    id: c.id,
    nome: c.nome,
    telefone: c.telefone ?? null,
    apelido: c.apelido ?? null,
    credito_centavos: centavos(c.credito),
    criado_em: new Date(c.criado_ms).toISOString(),
  };
}

function tratar(pedido, ctx) {
  const c = ctx.dados.clientes[pedido.caminho.split("/")[2]];
  if (!c) return { status: 404, cabecalhos: { "Content-Type": "application/problem+json" }, corpo: { title: "Cliente não encontrado", status: 404 } };
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: representar(c) };
}
''',
     L("Uma função `representar` é a **allowlist de saída**: ela lista o que sai, e campo novo no registro (um `token_reset` amanhã) não vaza por acidente. A conversão de dinheiro fica em inteiros: `\"7.5\"` vira 7 × 100 + 50, completando a fração com zeros. O `?? null` mantém a forma estável que o contrato promete: a chave sempre existe.",
       "A `representar` function is the **output allowlist**: it lists what goes out, so a new field in the record (a `token_reset` tomorrow) doesn't leak by accident. The money conversion stays in integers: `\"7.5\"` becomes 7 × 100 + 50, padding the fraction with zeros. The `?? null` keeps the stable shape the contract promises: the key always exists."),
     [L("Se o registro ganhar um campo secreto amanhã, o seu código o devolveria sem ninguém perceber?", "If the record gains a secret field tomorrow, would your code return it without anyone noticing?"),
      L("Monte um objeto novo campo a campo. Para os centavos: `const [reais, fracao = \"\"] = c.credito.split(\".\")` e `(fracao + \"00\").slice(0, 2)`.", "Build a new object field by field. For the cents: `const [reais, fracao = \"\"] = c.credito.split(\".\")` and `(fracao + \"00\").slice(0, 2)`.")]),
   oficina(L("Agora o `PATCH /clientes/{id}` que a Estação Leste usa. `representar()` já está pronta. Aceite só `application/merge-patch+json` (outro tipo: **415** com `Accept-Patch: application/merge-patch+json`). O corpo precisa ser um objeto JSON (senão **400**). Só `nome`, `telefone` e `apelido` são editáveis; qualquer outro campo no patch dá **422**. Aplique o Merge Patch (ausente mantém, null remove) **numa cópia**, confira que `nome` continua uma string não vazia (senão **422**) e só então grave e responda **200** com a representação.",
       "Now the `PATCH /clientes/{id}` that East Station uses. `representar()` is ready. Accept only `application/merge-patch+json` (any other type: **415** with `Accept-Patch: application/merge-patch+json`). The body must be a JSON object (otherwise **400**). Only `nome`, `telefone` and `apelido` are editable; any other field in the patch gives **422**. Apply the Merge Patch (absent keeps, null removes) **to a copy**, check that `nome` is still a non-empty string (otherwise **422**) and only then store it and reply **200** with the representation."),
     r'''function centavos(decimal) {
  const [reais, fracao = ""] = decimal.split(".");
  return Number(reais) * 100 + Number((fracao + "00").slice(0, 2));
}
function representar(c) {
  return { id: c.id, nome: c.nome, telefone: c.telefone ?? null, apelido: c.apelido ?? null,
           credito_centavos: centavos(c.credito), criado_em: new Date(c.criado_ms).toISOString() };
}

function tratar(pedido, ctx) {
  const c = ctx.dados.clientes[pedido.caminho.split("/")[2]];
  if (!c) return { status: 404, cabecalhos: { "Content-Type": "application/problem+json" }, corpo: { title: "Cliente não encontrado", status: 404 } };
  // TODO: só aceitar application/merge-patch+json (415 com Accept-Patch)
  // TODO: só nome, telefone e apelido; null remove, ausente mantém
  // TODO: validar o resultado ANTES de gravar (nome é obrigatório)
  Object.assign(c, pedido.corpo);
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: representar(c) };
}
''',
     [{"nome": L("Trocar só o telefone mantém o resto", "Changing only the phone keeps the rest"), "dados": {"clientes": _clientes_oficina},
       "passos": [passo({"metodo": "PATCH", "rota": "/clientes/cli_ana", "cabecalhos": {"Content-Type": "application/merge-patch+json"}, "corpo": {"telefone": "+55 11 98888-0000"}},
                        {"status": 200, "campos": {"telefone": "+55 11 98888-0000", "nome": "Ana", "apelido": "Aninha", "credito_centavos": 1990}, "naoTem": ["senha_hash"], "dados": {"clientes.cli_ana.telefone": "+55 11 98888-0000"}})]},
      {"nome": L("null apaga o apelido", "null removes the nickname"), "dados": {"clientes": _clientes_oficina},
       "passos": [passo({"metodo": "PATCH", "rota": "/clientes/cli_ana", "cabecalhos": {"Content-Type": "application/merge-patch+json"}, "corpo": {"apelido": None}},
                        {"status": 200, "campos": {"apelido": None, "nome": "Ana"}})]},
      {"nome": L("Patch que apaga o nome: 422, e nem o telefone muda", "A patch that removes the name: 422, and not even the phone changes"), "dados": {"clientes": _clientes_oficina},
       "passos": [passo({"metodo": "PATCH", "rota": "/clientes/cli_ana", "cabecalhos": {"Content-Type": "application/merge-patch+json"}, "corpo": {"telefone": "+55 11 90000-0000", "nome": None}},
                        {"status": 422, "dados": {"clientes.cli_ana.nome": "Ana", "clientes.cli_ana.telefone": "+55 11 97777-0000"}})]},
      {"nome": L("application/json não é Merge Patch: 415 com Accept-Patch", "application/json isn't Merge Patch: 415 with Accept-Patch"), "dados": {"clientes": _clientes_oficina},
       "passos": [passo({"metodo": "PATCH", "rota": "/clientes/cli_ana", "cabecalhos": {"Content-Type": "application/json"}, "corpo": {"telefone": "+55 11 98888-0000"}},
                        {"status": 415, "cabecalhos": {"Accept-Patch": "application/merge-patch+json"}, "dados": {"clientes.cli_ana.telefone": "+55 11 97777-0000"}})]},
      {"nome": L("Campo somente leitura no patch: 422, crédito intacto", "A read-only field in the patch: 422, credit untouched"), "dados": {"clientes": _clientes_oficina},
       "passos": [passo({"metodo": "PATCH", "rota": "/clientes/cli_ana", "cabecalhos": {"Content-Type": "application/merge-patch+json; charset=utf-8"}, "corpo": {"credito_centavos": 999999}},
                        {"status": 422, "dados": {"clientes.cli_ana.credito": "19.90"}, "naoTem": ["credito_centavos"]})]}],
     r'''function centavos(decimal) {
  const [reais, fracao = ""] = decimal.split(".");
  return Number(reais) * 100 + Number((fracao + "00").slice(0, 2));
}
function representar(c) {
  return { id: c.id, nome: c.nome, telefone: c.telefone ?? null, apelido: c.apelido ?? null,
           credito_centavos: centavos(c.credito), criado_em: new Date(c.criado_ms).toISOString() };
}

const EDITAVEIS = ["nome", "telefone", "apelido"];
const tipoDeMidia = (valor) => (valor || "").split(";")[0].trim().toLowerCase();

function problema(status, title, extras = {}) {
  return { status, cabecalhos: { "Content-Type": "application/problem+json", ...extras }, corpo: { title, status } };
}

function tratar(pedido, ctx) {
  const id = pedido.caminho.split("/")[2];
  const atual = ctx.dados.clientes[id];
  if (!atual) return problema(404, "Cliente não encontrado");

  if (tipoDeMidia(pedido.cabecalhos["content-type"]) !== "application/merge-patch+json") {
    return problema(415, "Use application/merge-patch+json", { "Accept-Patch": "application/merge-patch+json" });
  }
  const patch = pedido.corpo;
  if (patch === null || typeof patch !== "object" || Array.isArray(patch)) {
    return problema(400, "O patch precisa ser um objeto JSON");
  }
  const proibidos = Object.keys(patch).filter((campo) => !EDITAVEIS.includes(campo));
  if (proibidos.length) return problema(422, "Campos que não podem ser alterados: " + proibidos.join(", "));

  const novo = { ...atual }; // o registro guardado só muda se tudo der certo
  for (const [campo, valor] of Object.entries(patch)) {
    if (valor === null) delete novo[campo];
    else novo[campo] = valor;
  }
  if (typeof novo.nome !== "string" || novo.nome.trim() === "") return problema(422, "nome é obrigatório");

  ctx.dados.clientes[id] = novo;
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: representar(novo) };
}
''',
     L("Três portas antes de mexer em qualquer coisa: **formato** (415 com `Accept-Patch`, que a RFC 5789 recomenda nesse caso), **forma** (objeto JSON, senão 400) e **campos editáveis** (somente leitura dá 422). Depois, o Merge Patch numa **cópia**: assim o patch com `nome: null` é recusado com o recurso intacto, telefone incluído. O `Object.assign` do Tico gravava null em vez de remover, aceitava `credito_centavos` (que nem existe no registro) e mudava o objeto guardado antes de qualquer conferência.",
       "Three gates before touching anything: **format** (415 with `Accept-Patch`, which RFC 5789 recommends in that case), **shape** (a JSON object, otherwise 400) and **editable fields** (read-only gives 422). Then the Merge Patch on a **copy**: that way the patch with `nome: null` is refused with the resource intact, phone included. Tico's `Object.assign` stored null instead of removing, accepted `credito_centavos` (which doesn't even exist in the record) and changed the stored object before any check."),
     [L("Se você aplicar o patch direto no registro guardado e só depois descobrir que o nome sumiu, o que fica gravado?", "If you apply the patch straight to the stored record and only then find the name is gone, what stays stored?"),
      L("`const novo = { ...atual }`; para cada `[campo, valor]` do patch, `valor === null ? delete novo[campo] : novo[campo] = valor`; valide `novo` e só então `ctx.dados.clientes[id] = novo`.", "`const novo = { ...atual }`; for each `[campo, valor]` in the patch, `valor === null ? delete novo[campo] : novo[campo] = valor`; validate `novo` and only then `ctx.dados.clientes[id] = novo`.")])],
  oficina(L("Caso novo: a configuração de cada estação é um documento aninhado (`ctx.dados.configs[estacao]`), e `PATCH /estacoes/{estacao}/config` recebe um Merge Patch com objetos dentro de objetos. Implemente a regra completa da RFC 7396: objeto no patch é **mesclado recursivamente**, null remove **naquele nível**, qualquer outro valor (inclusive lista) **substitui**. Grave o resultado e responda **200** com a configuração inteira. (Content-Type já foi conferido.)",
       "New case: each station's configuration is a nested document (`ctx.dados.configs[estacao]`), and `PATCH /estacoes/{estacao}/config` receives a Merge Patch with objects inside objects. Implement the full RFC 7396 rule: an object in the patch is **merged recursively**, null removes **at that level**, any other value (lists included) **replaces**. Store the result and reply **200** with the whole configuration. (Content-Type has already been checked.)"),
     r'''function tratar(pedido, ctx) {
  const estacao = pedido.caminho.split("/")[2];
  const config = { ...ctx.dados.configs[estacao] };
  // TODO: mesclar objetos aninhados em vez de trocar o objeto inteiro
  for (const [campo, valor] of Object.entries(pedido.corpo)) {
    if (valor === null) delete config[campo];
    else config[campo] = valor;
  }
  ctx.dados.configs[estacao] = config;
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: config };
}
''',
     [{"nome": L("Objeto aninhado é mesclado, não trocado", "A nested object is merged, not replaced"), "dados": {"configs": {"sul": _config_sul}},
       "passos": [passo({"metodo": "PATCH", "rota": "/estacoes/sul/config", "cabecalhos": {"Content-Type": "application/merge-patch+json"}, "corpo": {"janela": {"fim": "20:00"}}},
                        {"status": 200, "campos": {"janela": {"inicio": "08:00", "fim": "20:00"}, "fuso": "America/Sao_Paulo"}})]},
      {"nome": L("null aninhado remove só aquela chave", "A nested null removes only that key"), "dados": {"configs": {"sul": _config_sul}},
       "passos": [passo({"metodo": "PATCH", "rota": "/estacoes/sul/config", "cabecalhos": {"Content-Type": "application/merge-patch+json"}, "corpo": {"avisos": {"sms": None}}},
                        {"status": 200, "campos": {"avisos": {"email": "sul@atlas"}}, "dados": {"configs.sul.avisos": {"email": "sul@atlas"}}})]},
      {"nome": L("Lista é trocada inteira", "A list is replaced whole"), "dados": {"configs": {"sul": _config_sul}},
       "passos": [passo({"metodo": "PATCH", "rota": "/estacoes/sul/config", "cabecalhos": {"Content-Type": "application/merge-patch+json"}, "corpo": {"itens_favoritos": ["fungo"]}},
                        {"status": 200, "campos": {"itens_favoritos": ["fungo"], "janela.inicio": "08:00"}})]},
      {"nome": L("Objeto novo não guarda os null de dentro", "A new object doesn't keep the nulls inside it"), "dados": {"configs": {"sul": _config_sul}},
       "passos": [passo({"metodo": "PATCH", "rota": "/estacoes/sul/config", "cabecalhos": {"Content-Type": "application/merge-patch+json"}, "corpo": {"limites": {"diario": 500, "extra": None}}},
                        {"status": 200, "campos": {"limites": {"diario": 500}}})]},
      {"nome": L("Valor simples no lugar de um objeto substitui", "A plain value in place of an object replaces it"), "dados": {"configs": {"sul": _config_sul}},
       "passos": [passo({"metodo": "PATCH", "rota": "/estacoes/sul/config", "cabecalhos": {"Content-Type": "application/merge-patch+json"}, "corpo": {"janela": "qualquer"}},
                        {"status": 200, "campos": {"janela": "qualquer", "avisos.email": "sul@atlas"}})]}],
     r'''const ehObjeto = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

// RFC 7396, seção 2, sem alterar o alvo original.
function mesclar(alvo, patch) {
  if (!ehObjeto(patch)) return patch; // lista, texto, número: substitui
  const resultado = ehObjeto(alvo) ? { ...alvo } : {};
  for (const [chave, valor] of Object.entries(patch)) {
    if (valor === null) delete resultado[chave];
    else resultado[chave] = mesclar(resultado[chave], valor);
  }
  return resultado;
}

function tratar(pedido, ctx) {
  const estacao = pedido.caminho.split("/")[2];
  const nova = mesclar(ctx.dados.configs[estacao], pedido.corpo);
  ctx.dados.configs[estacao] = nova;
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: nova };
}
''',
     L("O algoritmo da RFC 7396 é recursivo e curto: se o patch não é objeto, ele **é** o novo valor; se é, cada chave com null sai e cada outra chave é mesclada de novo com o que havia ali. Quando o alvo não era objeto (ou não existia), a mescla começa de `{}`, e por isso `\"extra\": null` dentro de `limites` não é gravado. Listas não são objetos aqui: são trocadas inteiras.",
       "The RFC 7396 algorithm is short and recursive: if the patch isn't an object, it **is** the new value; if it is, each key with null goes and every other key is merged again with whatever was there. When the target wasn't an object (or didn't exist), the merge starts from `{}`, which is why `\"extra\": null` inside `limites` isn't stored. Lists don't count as objects here: they are replaced whole."),
     [L("Se o valor no patch é um objeto, com o que ele deve ser mesclado?", "If the value in the patch is an object, what should it be merged with?"),
      L("`function mesclar(alvo, patch)`: se `patch` não é objeto, `return patch`; senão comece de `{ ...alvo }` (ou `{}`) e chame `mesclar(resultado[chave], valor)` para cada chave.", "`function mesclar(alvo, patch)`: if `patch` isn't an object, `return patch`; otherwise start from `{ ...alvo }` (or `{}`) and call `mesclar(resultado[chave], valor)` for each key.")]),
  L("Monte a resposta **campo a campo** a partir do registro, com os tipos do contrato, e aplique patch **numa cópia** que só é gravada depois de validada.", "Build the response **field by field** from the record, with the contract's types, and apply patches **to a copy** that is only stored once validated."),
  [escolha(L("Qual conversão de `\"0.29\"` para centavos é segura?", "Which conversion of `\"0.29\"` to cents is safe?"),
     [(L("parseInt(Number(\"0.29\") * 100)", "parseInt(Number(\"0.29\") * 100)"), False, L("Dá 28: o float fica abaixo de 29 e parseInt corta.", "It gives 28: the float lands below 29 and parseInt truncates.")),
      (L("Separar \"0\" e \"29\" e somar 0 × 100 + 29", "Split \"0\" and \"29\" and add 0 × 100 + 29"), True, L("Isso: só inteiros, nenhum arredondamento.", "Right: integers only, no rounding.")),
      (L("Number(\"0.29\").toFixed(2) e tirar o ponto", "Number(\"0.29\").toFixed(2) and drop the point"), False, L("Passa por float e arredonda; com mais casas no texto, o erro aparece.", "It goes through a float and rounds; with more decimal places in the text, the error shows up."))],
     L("Texto decimal para centavos: inteiros, sem float no meio.", "Decimal text to cents: integers, no float in between."),
     [L("Qual delas nunca usa número com casas decimais?", "Which one never uses a number with decimal places?"), L("Separe pela vírgula decimal.", "Split at the decimal point.")]),
   escolha(L("Um Merge Patch com `{\"nome\": null}` chega para um recurso em que nome é obrigatório. O que o servidor faz?", "A Merge Patch with `{\"nome\": null}` arrives for a resource where the name is required. What does the server do?"),
     [(L("Remove o nome e responde 200", "Removes the name and replies 200"), False, L("O recurso ficaria inválido.", "The resource would be left invalid.")),
      (L("Ignora o null e responde 200", "Ignores the null and replies 200"), False, L("O cliente acha que apagou, e nada mudou.", "The client thinks it deleted it, and nothing changed.")),
      (L("Responde 422 e não grava nada", "Replies 422 and stores nothing"), True, L("Isso: o resultado é validado antes de gravar.", "Right: the result is validated before storing."))],
     L("Aplique na cópia, valide o resultado, grave só se passar.", "Apply to a copy, validate the result, store only if it passes."),
     [L("Como fica o recurso depois do patch?", "What does the resource look like after the patch?"), L("Recurso inválido não é gravado.", "An invalid resource isn't stored.")])],
  resumo=L("O registro interno não tem a forma do contrato, e o código precisa traduzir e mesclar sem vazar nem estragar nada.", "The internal record doesn't have the contract's shape, and the code must translate and merge without leaking or breaking anything."),
  oficina=True))

# ======================= Mundo 3 · Validation =======================
M.append(missao("m03a", 3, L("A peneira na borda", "The sieve at the edge"), "tico",
  L("02:14 de domingo. Uma conta criada cinco minutos antes mandou `POST /usuarios` com `\"papel\": \"admin\"` no corpo, e virou administradora. Às 02:20, a mesma conta mandou `POST /pedidos` com `\"preco_centavos\": 0`, e o pedido saiu de graça. Às 02:31, um JSON quebrado gerou um 500 com o stack trace e a consulta SQL inteira no corpo. O Tico jura que \"o front-end nem mostra esses campos\".",
    "02:14 on Sunday. An account created five minutes earlier sent `POST /usuarios` with `\"papel\": \"admin\"` in the body, and became an administrator. At 02:20, the same account sent `POST /pedidos` with `\"preco_centavos\": 0`, and the order went out for free. At 02:31, a broken JSON produced a 500 with the stack trace and the whole SQL query in the body. Tico swears that \"the front end doesn't even show those fields\"."),
  L("Tudo que chega pela rede é entrada não confiável, venha do seu front-end ou não. A validação acontece **na borda**, antes de qualquer regra de negócio, com um **esquema** por operação que diz quais campos existem, de que tipo e com quais limites (faixa, tamanho de string, número de itens, profundidade); o que não está na lista **não entra** (allowlist). Isso fecha o **mass assignment**, metade do risco **API3:2023 Broken Object Property Level Authorization** da OWASP (a outra metade é expor propriedades demais na resposta). Quando recusa, a API responde **400** se nem dá para ler o corpo (JSON malformado) e **422** se dá para ler mas as regras não passam, com um corpo **RFC 9457** (`application/problem+json`) que lista os erros por campo. Nunca stack trace, SQL ou nomes internos.",
    "Everything arriving over the network is untrusted input, whether it comes from your own front end or not. Validation happens **at the edge**, before any business rule, with one **schema** per operation stating which fields exist, their types and their limits (range, string length, item count, depth); anything not on the list **doesn't get in** (allowlist). That closes off **mass assignment**, half of OWASP's **API3:2023 Broken Object Property Level Authorization** risk (the other half is exposing too many properties in responses). When it rejects, the API answers **400** if the body can't even be read (malformed JSON) and **422** if it can be read but the rules fail, with an **RFC 9457** body (`application/problem+json`) listing errors per field. Never a stack trace, SQL or internal names."),
  [termo(L("Mass assignment", "Mass assignment"), L("Copiar o corpo do pedido direto para o objeto interno, deixando o cliente gravar campos que não deveria.", "Copying the request body straight into the internal object, letting the client write fields it shouldn't.")),
   termo(L("Allowlist", "Allowlist"), L("Lista do que é permitido; todo o resto é recusado ou descartado.", "A list of what is allowed; everything else is rejected or dropped.")),
   termo(L("Problem Details", "Problem Details"), L("RFC 9457: formato JSON padrão de erro, com type, title, status, detail e extensões.", "RFC 9457: a standard JSON error format, with type, title, status, detail and extensions.")),
   termo(L("JSON Pointer", "JSON Pointer"), L("RFC 6901: caminho até um valor no JSON, como /itens/2/qtd.", "RFC 6901: a path to a value in JSON, such as /itens/2/qtd."))],
  [escolha(L("O Tico propõe validar `qtd` e `preco` dentro do serviço de pedidos, depois de abrir a transação e reservar o estoque. Por que a Ada prefere validar antes, na borda?", "Tico suggests validating `qtd` and `preco` inside the order service, after opening the transaction and reserving stock. Why does Ada prefer to validate earlier, at the edge?"),
     [(L("Porque entrada inválida não deve tocar estado nenhum", "Because invalid input shouldn't touch any state"), True, L("Isso. Recusar antes evita reservas pela metade, transações desfeitas e logs confusos, e dá um erro preciso ao cliente.", "Right. Rejecting early avoids half-made reservations, rolled-back transactions and confusing logs, and gives the client a precise error.")),
      (L("Porque a validação na borda dispensa regras de negócio", "Because edge validation makes business rules unnecessary"), False, L("A borda confere forma e limites. \"Tem estoque?\" ou \"pode pedir isso?\" continuam no domínio.", "The edge checks shape and limits. \"Is there stock?\" or \"may they order this?\" stay in the domain.")),
      (L("Porque o front-end já validou e a borda só confirma", "Because the front end already validated and the edge just confirms"), False, L("O front-end ajuda a pessoa; não protege nada. Qualquer um manda o pedido direto com curl.", "The front end helps the person; it protects nothing. Anyone can send the request directly with curl."))],
     L("A borda é o ponto em que **dados externos viram dados confiáveis**. Ali entram tipo, formato, faixa, tamanho e campos permitidos. Regra que depende do estado (estoque, saldo, permissão do recurso) continua no domínio, mas recebe dados já limpos.", "The edge is where **external data becomes trusted data**. Type, format, range, size and allowed fields are checked there. Rules that depend on state (stock, balance, permission on the resource) stay in the domain, but receive data that's already clean."),
     [L("O que acontece com a reserva de estoque se qtd for -3?", "What happens to the stock reservation if qtd is -3?"), L("Quem garante que o pedido veio do front-end?", "Who guarantees the request came from the front end?")]),
   classificar(L("Estes pedidos chegaram a `POST /pedidos`. Qual status cada um merece?", "These requests reached `POST /pedidos`. Which status does each deserve?"),
     [("400", L("400 Bad Request", "400 Bad Request")), ("413", L("413 Content Too Large", "413 Content Too Large")), ("415", L("415 Unsupported Media Type", "415 Unsupported Media Type")), ("422", L("422 Unprocessable Content", "422 Unprocessable Content"))],
     [(L('Corpo {"item":"semente","qtd":12, (JSON cortado)', 'Body {"item":"semente","qtd":12, (truncated JSON)'), "400"),
      (L('JSON válido com "qtd": -3', 'Valid JSON with "qtd": -3'), "422"),
      (L('JSON válido com "entrega": "2026-02-30"', 'Valid JSON with "entrega": "2026-02-30"'), "422"),
      (L('JSON válido com "qtd": "doze"', 'Valid JSON with "qtd": "doze"'), "422"),
      (L("Corpo JSON com Content-Type: text/csv", "JSON body with Content-Type: text/csv"), "415"),
      (L("Corpo de 12 MB num endpoint com limite de 1 MB", "12 MB body on an endpoint with a 1 MB limit"), "413"),
      (L('JSON válido de 900 KB com 50.000 elementos em "itens"; o esquema aceita no máximo 100', 'Valid 900 KB JSON with 50,000 elements in "itens"; the schema allows at most 100'), "422")],
     L("A regra deste curso: **400** quando o servidor nem consegue interpretar a sintaxe; **422** quando o JSON é legível, mas viola o esquema ou as regras (tipo errado, faixa, data impossível). Muitas APIs usam 400 para os dois, e isso é aceitável se for **consistente e documentado**. 413 e 415 são mais específicos e vêm antes: tamanho e formato do corpo. O teto de bytes não basta: o esquema também limita strings, listas e profundidade do JSON, senão 50.000 itens leves cabem em 1 MB e cada um vira uma consulta. É o **API4:2023 Unrestricted Resource Consumption** da OWASP.", "This course's rule: **400** when the server can't even parse the syntax; **422** when the JSON is readable but breaks the schema or rules (wrong type, range, impossible date). Many APIs use 400 for both, and that's acceptable if it's **consistent and documented**. 413 and 415 are more specific and come first: body size and format. A byte ceiling isn't enough: the schema also caps strings, lists and JSON depth, or 50,000 lightweight items fit in 1 MB and each one becomes a query. That's OWASP's **API4:2023 Unrestricted Resource Consumption**."),
     [L("Primeiro: dá para ler o corpo? Se dá, ele cumpre as regras?", "First: can the body be read? If so, does it follow the rules?"), L("\"doze\" é um JSON perfeito; só não é um inteiro.", "\"doze\" is perfectly good JSON; it just isn't an integer.")]),
   escolha(L("Três propostas de resposta para `{\"qtd\": -3, \"entrega\": \"2026-02-30\"}`. Qual a colônia deve adotar?", "Three proposed responses to `{\"qtd\": -3, \"entrega\": \"2026-02-30\"}`. Which should the colony adopt?"),
     [(L("A: 422 em problem+json, um erro por campo", "A: 422 in problem+json, one error per field"), True, L("Isso. Status certo, formato padrão (RFC 9457) e os dois erros de uma vez, cada um com o ponteiro do campo.", "Right. The correct status, a standard format (RFC 9457) and both errors at once, each with the field's pointer.")),
      (L("B: 400 em text/plain dizendo \"Dados inválidos\"", "B: 400 in text/plain saying \"Dados inválidos\""), False, L("O cliente não sabe qual campo corrigir e vai tentar no escuro, um pedido por vez.", "The client doesn't know which field to fix and will try blindly, one request at a time.")),
      (L("C: 422 só com o primeiro erro encontrado", "C: 422 with only the first error found"), False, L("Obriga o cliente a descobrir os erros um a um: corrige qtd, manda de novo, descobre a data.", "It forces the client to discover errors one by one: fix qtd, resend, discover the date."))],
     L("A RFC 9457 define `type`, `title`, `status`, `detail` e `instance`, e permite extensões. Uma extensão comum é `errors`, uma lista com `pointer` (JSON Pointer do campo) e `detail`. Devolver **todos** os erros de validação de uma vez poupa idas e voltas.", "RFC 9457 defines `type`, `title`, `status`, `detail` and `instance`, and allows extensions. A common extension is `errors`, a list with `pointer` (the field's JSON Pointer) and `detail`. Returning **all** validation errors at once saves round trips."),
     [L("Qual resposta deixa o cliente corrigir tudo numa tentativa só?", "Which response lets the client fix everything in one attempt?"), L("Formato padrão, status certo e todos os campos com problema.", "Standard format, correct status and every problem field.")],
     contexto=troca(L("Resposta A", "Response A"), 'HTTP/1.1 422 Unprocessable Content\nContent-Type: application/problem+json\n\n{\n  "type": "https://api.atlas/erros/validacao",\n  "title": "Pedido inválido",\n  "status": 422,\n  "errors": [\n    {"pointer": "#/qtd", "detail": "deve ser maior que 0"},\n    {"pointer": "#/entrega", "detail": "data inexistente"}\n  ]\n}')),
   multipla(L("O 500 das 02:31 devolveu muita coisa. O que **nunca** deveria aparecer numa resposta de erro para o cliente?", "The 02:31 500 returned a lot. What should **never** appear in an error response to the client?"),
     [(L("O stack trace com nomes de arquivos e linhas", "The stack trace with file names and line numbers"), True),
      (L("A consulta SQL que falhou", "The SQL query that failed"), True),
      (L("O nome interno do servidor de banco (db-prod-03.interno)", "The database server's internal name (db-prod-03.interno)"), True),
      (L("A versão exata do framework", "The exact framework version"), True),
      (L("Um id de correlação para o suporte achar o log", "A correlation id so support can find the log"), False),
      (L("Qual campo falhou e qual regra ele quebrou", "Which field failed and which rule it broke"), False)],
     L("Stack trace, SQL, hosts e versões são um **mapa para o atacante**: mostram tabelas, bibliotecas com falhas conhecidas e onde mirar. O detalhe vai para o **log**, ligado à resposta por um **id de correlação**. Já dizer ao cliente o que ele errou é exatamente o que ajuda.", "Stack traces, SQL, hosts and versions are **a map for an attacker**: they reveal tables, libraries with known flaws and where to aim. The detail goes to the **log**, linked to the response by a **correlation id**. Telling the client what they got wrong, on the other hand, is exactly what helps."),
     [L("O que serve ao cliente e o que serve a quem quer atacar?", "What serves the client and what serves someone attacking?"), L("Detalhe interno vai para o log; a resposta leva só uma referência.", "Internal detail goes to the log; the response carries only a reference.")]),
   escolha(L("O handler de usuários faz `usuario.atualizar(**corpo)`. Qual correção fecha o caso das 02:14 de verdade?", "The users handler does `usuario.atualizar(**corpo)`. Which fix truly closes the 02:14 case?"),
     [(L("Esconder o campo papel no formulário do front-end", "Hide the papel field in the front end's sign-up form"), False, L("Já estava escondido. O atacante mandou o pedido direto, sem passar pelo formulário.", "It was already hidden. The attacker sent the request directly, bypassing the form.")),
      (L("Apagar papel do corpo antes de atualizar", "Delete papel from the body before updating"), False, L("É uma denylist: protege papel, mas não verificado, saldo ou o próximo campo sensível que alguém criar.", "It's a denylist: it protects papel, but not verificado, saldo or the next sensitive field someone adds.")),
      (L("Esquema de entrada só com nome, email e apelido", "Input schema: only nome, email and apelido"), True, L("Isso. Allowlist por operação: o que não está no esquema não chega ao objeto. Campo novo no modelo não vira campo gravável por acidente.", "Right. A per-operation allowlist: anything not in the schema never reaches the object. A new model field doesn't become writable by accident."))],
     L("**Mass assignment** é o lado de escrita do **API3:2023 BOPLA**: o cliente grava uma propriedade que não deveria. A defesa é **allowlist por operação** (um esquema para criar, outro para atualizar, outro para administradores), nunca copiar o corpo inteiro para o modelo.", "**Mass assignment** is the write side of **API3:2023 BOPLA**: the client writes a property it shouldn't. The defence is a **per-operation allowlist** (one schema for create, another for update, another for administrators), never copying the whole body into the model."),
     [L("O que acontece no mês que vem, quando alguém criar o campo saldo no modelo?", "What happens next month, when someone adds a saldo field to the model?"), L("Liste o que pode, em vez do que não pode.", "List what's allowed, rather than what isn't.")]),
   escolha(L("Depois do conserto, a Dona Ruth olha a resposta de `GET /usuarios/me` e franze a testa. Qual é o problema que sobrou?", "After the fix, Dona Ruth looks at the `GET /usuarios/me` response and frowns. What problem is left?"),
     [(L("A resposta deveria vir em XML", "The response should be in XML"), False, L("O formato está certo; o problema é o que vai dentro dele.", "The format is fine; the problem is what goes inside it.")),
      (L("Propriedades internas expostas, como senha_hash", "Internal properties exposed, such as senha_hash"), True, L("Isso. É a outra metade do BOPLA: a resposta expõe propriedades que o cliente não deveria ver.", "Right. It's the other half of BOPLA: the response exposes properties the client shouldn't see.")),
      (L("Faltam os pedidos do usuário na mesma resposta", "The user's orders are missing from the same response"), False, L("Pedidos têm a própria rota. Pôr tudo junto só pioraria a exposição.", "Orders have their own route. Putting everything together would only make exposure worse."))],
     L("O BOPLA tem dois lados: **escrita** (mass assignment) e **leitura** (expor propriedades demais, o antigo \"excessive data exposure\"). A defesa é a mesma: um **esquema de saída** com allowlist, em vez de serializar o objeto interno inteiro e confiar que o front-end esconda.", "BOPLA has two sides: **writing** (mass assignment) and **reading** (exposing too many properties, the former \"excessive data exposure\"). The defence is the same: an **output schema** with an allowlist, instead of serialising the whole internal object and trusting the front end to hide things."),
     [L("O que um atacante faria com cada campo dessa resposta?", "What would an attacker do with each field in this response?"), L("Allowlist vale para entrada e para saída.", "Allowlists apply to input and output.")],
     contexto=troca(L("GET /usuarios/me", "GET /usuarios/me"), '{\n  "id": "usr_9fK2",\n  "nome": "Bia",\n  "email": "bia@sul.atlas",\n  "senha_hash": "$2b$12$Qe...",\n  "papel": "estacao",\n  "tentativas_login": 0,\n  "token_reset": "a81f..."\n}')),
   bancada(L("Ajuste a borda da API para fechar os três incidentes de domingo.", "Set up the API edge to close Sunday's three incidents."),
     [("campos", L("Campos do corpo", "Body fields"), [("tudo", L("copiar tudo para o modelo", "copy everything into the model")), ("deny", L("remover papel e copiar o resto", "remove papel and copy the rest")), ("allow", L("esquema com allowlist por operação", "schema with a per-operation allowlist"))]),
      ("regra", L("Corpo legível que quebra regras", "Readable body that breaks rules"), [("500", L("deixar estourar (500)", "let it blow up (500)")), ("400txt", L("400 com texto \"Erro\"", "400 with text \"Erro\"")), ("422p", L("422 problem+json com erros por campo", "422 problem+json with per-field errors"))]),
      ("quebrado", L("JSON malformado", "Malformed JSON"), [("stack", L("500 com stack trace", "500 with stack trace")), ("400p", L("400 problem+json", "400 problem+json")), ("422p", L("422 problem+json", "422 problem+json"))])],
     {"campos": "tudo", "regra": "500", "quebrado": "stack"},
     [teste(L("Conta nova pede papel de admin", "New account asks for the admin role"), 'POST /usuarios\nContent-Type: application/json\n\n{"nome":"Bia","email":"bia@sul.atlas","papel":"admin"}',
        [caso({"campos": ["allow", "deny"]}, "201 Created\n{\"id\":\"usr_9fK2\",\"nome\":\"Bia\",\"papel\":\"estacao\"}", True),
         caso({}, L("201 Created · {\"papel\":\"admin\"} · uma conta de 5 minutos agora administra a colônia", "201 Created · {\"papel\":\"admin\"} · a 5-minute-old account now runs the colony"), False)]),
      teste(L("Pedido com preço escolhido pelo cliente", "Order with a client-chosen price"), 'POST /pedidos\nContent-Type: application/json\n\n{"item":"semente","qtd":12,"preco_centavos":0}',
        [caso({"campos": "allow"}, L("201 Created · preço calculado pelo servidor: 23880 centavos", "201 Created · price computed by the server: 23880 cents"), True),
         caso({}, L("201 Created · pedido #4540 com preco_centavos 0 · 12 sementes de graça", "201 Created · order #4540 with preco_centavos 0 · 12 free seeds"), False)]),
      teste(L("Quantidade negativa", "Negative quantity"), 'POST /pedidos\nContent-Type: application/json\n\n{"item":"semente","qtd":-3}',
        [caso({"regra": "422p"}, "422 Unprocessable Content\nContent-Type: application/problem+json\n{\"errors\":[{\"pointer\":\"#/qtd\",\"detail\":\"deve ser maior que 0\"}]}", True),
         caso({"regra": "400txt"}, L("400 Bad Request · \"Erro\" · a estação não sabe qual campo corrigir e abre um chamado", "400 Bad Request · \"Erro\" · the station doesn't know which field to fix and opens a ticket"), False),
         caso({}, L("500 · estoque reservado com -3 sacos e o saldo subiu 3", "500 · stock reserved with -3 bags and the balance went up by 3"), False)]),
      teste(L("JSON cortado no meio", "JSON cut off midway"), 'POST /pedidos\nContent-Type: application/json\n\n{"item":"semente","qtd":12,',
        [caso({"quebrado": "400p"}, "400 Bad Request\nContent-Type: application/problem+json\n{\"title\":\"JSON malformado\",\"detail\":\"fim inesperado na posição 27\"}", True),
         caso({"quebrado": "422p"}, L("422 Unprocessable Content · mas o corpo nem pôde ser lido; o painel conta como erro de regra e esconde um cliente com bug de serialização", "422 Unprocessable Content · but the body couldn't even be read; the dashboard counts it as a rule error and hides a client with a serialisation bug"), False),
         caso({}, "500 Internal Server Error\nJSONDecodeError at /srv/atlas/pedidos/handler.py:88\nSELECT * FROM pedidos WHERE estacao_id = ...\nhost=db-prod-03.interno", False)])],
     {"campos": "allow", "regra": "422p", "quebrado": "400p"},
     L("A **allowlist por operação** fecha papel **e** preço de uma vez; a denylist só tira o campo que você lembrou. Corpo ilegível é **400**; corpo legível que quebra regras é **422**, os dois em `application/problem+json`, e nenhum vaza stack trace nem SQL. O preço é sempre do servidor: o cliente diz o que quer, não quanto custa. Descartar campo desconhecido, como a bancada faz com `papel` no 201, é aceitável em leitura tolerante; para campos sensíveis como `papel`, muitas APIs preferem recusar com 422, para o integrador ver o erro.", "A **per-operation allowlist** closes off role **and** price in one go; a denylist only removes the field you remembered. An unreadable body is a **400**; a readable body that breaks rules is a **422**, both as `application/problem+json`, and neither leaks a stack trace or SQL. The price always comes from the server: the client says what it wants, not what it costs. Dropping unknown fields, as the workbench does with `papel` on the 201, is acceptable for tolerant reading; for sensitive fields such as `papel`, many APIs prefer to reject with 422 so the integrator sees the error."),
     [L("A denylist protege o pedido com preco_centavos?", "Does the denylist protect the order with preco_centavos?"), L("Dá para ler o corpo cortado? Se não dá, não é erro de regra.", "Can the truncated body be read? If not, it isn't a rule error.")])],
  escolha(L("Um pedido com 5 itens chega com o **terceiro** item inválido (`qtd` igual a 0). Qual `pointer` vai no erro, seguindo JSON Pointer (RFC 6901)?", "An order with 5 items arrives with the **third** item invalid (`qtd` equal to 0). Which `pointer` goes in the error, following JSON Pointer (RFC 6901)?"),
     [(L('"#/itens/3/qtd"', '"#/itens/3/qtd"'), False, L("JSON Pointer conta a partir de zero: o índice 3 é o quarto item.", "JSON Pointer counts from zero: index 3 is the fourth item.")),
      (L('"#/itens/2/qtd"', '"#/itens/2/qtd"'), True, L("Isso: índice 2, a partir de zero, é o terceiro item.", "Right: index 2, counting from zero, is the third item.")),
      (L('"itens[3].qtd"', '"itens[3].qtd"'), False, L("Essa é uma notação de linguagem de programação, não JSON Pointer, e o índice também está errado.", "That's programming-language notation, not JSON Pointer, and the index is wrong too."))],
     L("JSON Pointer usa `/` entre os níveis e índices de lista **a partir de zero**: o terceiro item é `/itens/2`. O `#` na frente é a forma de fragmento de URI, como no exemplo da RFC 9457. Um ponteiro certo deixa o cliente destacar o campo exato na tela.", "JSON Pointer uses `/` between levels and **zero-based** list indexes: the third item is `/itens/2`. The leading `#` is the URI fragment form, as in the RFC 9457 example. A correct pointer lets the client highlight the exact field on screen."),
     [L("Listas em JSON Pointer começam em 0 ou em 1?", "Do lists in JSON Pointer start at 0 or 1?"), L("Primeiro item = 0, segundo = 1, terceiro = ?", "First item = 0, second = 1, third = ?")]),
  L("Valide **na borda**, com **allowlist** de campos na entrada e na saída, e recuse com **problem+json** que aponta cada campo, sem vazar nada interno.", "Validate **at the edge**, with a field **allowlist** on input and output, and reject with **problem+json** pointing at each field, leaking nothing internal."),
  [escolha(L("JSON perfeito, mas com `\"qtd\": \"doze\"`. Pela regra deste curso, qual status?", "Perfect JSON, but with `\"qtd\": \"doze\"`. Under this course's rule, which status?"),
     [(L("400 Bad Request", "400 Bad Request"), False, L("O corpo foi lido sem problema; falhou a regra de tipo.", "The body was read fine; the type rule failed.")),
      (L("422 Unprocessable Content", "422 Unprocessable Content"), True, L("Isso: legível, mas viola o esquema.", "Right: readable, but it breaks the schema.")),
      (L("415 Unsupported Media Type", "415 Unsupported Media Type"), False, L("O formato do corpo é JSON, como declarado.", "The body format is JSON, as declared."))],
     L("Legível e inválido = 422.", "Readable and invalid = 422."),
     [L("Dá para ler o JSON?", "Can the JSON be read?"), L("O problema é o tipo do campo.", "The problem is the field's type.")]),
   escolha(L("Qual defesa contra mass assignment aguenta campos novos no modelo?", "Which mass-assignment defence holds up when new fields are added to the model?"),
     [(L("Denylist de campos sensíveis", "A denylist of sensitive fields"), False, L("Campo novo não está na lista e passa.", "A new field isn't on the list and gets through.")),
      (L("Esconder campos no front-end", "Hiding fields in the front end"), False, L("O pedido pode ser mandado sem o front-end.", "The request can be sent without the front end.")),
      (L("Allowlist por operação", "A per-operation allowlist"), True, L("Isso: só entra o que foi listado.", "Right: only what's listed gets in."))],
     L("Allowlist: campo novo nasce fechado.", "Allowlist: new fields start closed."),
     [L("O que acontece com um campo que ninguém listou?", "What happens to a field nobody listed?"), L("Liste o permitido.", "List what's allowed.")])],
  resumo=L("Campos extras no corpo deram poder de admin e preço zero, e um erro vazou SQL.", "Extra body fields granted admin and a zero price, and an error leaked SQL.")))

M.append(missao("m03b", 3, L("Páginas que não mentem", "Pages that don't lie"), "ruth",
  L("A Estação Sul faz a conciliação noturna puxando `GET /pedidos?page=N&limit=50`, do mais novo para o mais antigo. Às 23:00 chegam 180 pedidos por minuto. Na terça, o relatório trouxe o pedido #4598 duas vezes e não trouxe o #4571. Na quarta, um parceiro pediu `limit=50000` e o estoque ficou 40 segundos travado. A Dona Ruth conhece esse filme: \"paginação parece detalhe até o dia em que o dinheiro não fecha\".",
    "South Station runs its nightly reconciliation by pulling `GET /pedidos?page=N&limit=50`, newest first. At 23:00, 180 orders arrive per minute. On Tuesday, the report had order #4598 twice and was missing #4571. On Wednesday, a partner asked for `limit=50000` and the stock service locked up for 40 seconds. Dona Ruth has seen this film before: \"pagination looks like a detail until the day the money doesn't add up\"."),
  L("**Offset** (`?page=3&limit=50`, ou `offset=100`) pede \"pule N itens\": se entram itens novos no topo enquanto o cliente pagina, a página seguinte **repete** itens; se saem itens, ela **pula** itens. Além disso, pular N fica caro com N grande. **Cursor** (keyset) pede \"depois deste item\": o servidor guarda a posição pela chave de ordenação, então inserções e remoções não deslocam a página. A ordenação precisa ser **estável e total**: `criado_em` sozinho empata, então desempate por `id`. O **cursor é opaco** (o cliente não monta nem decodifica), o **limite tem teto** e a próxima página vem pronta, no corpo ou no cabeçalho **Link** (RFC 8288), como faz a API do GitHub. Duas consequências práticas: um `total` exato obriga a contar a tabela inteira a cada página, então em tabelas grandes ele costuma ser omitido ou estimado; e o cursor pode expirar ou deixar de valer se a ordenação mudar, e aí a API responde 400 ou 410 e o cliente recomeça da primeira página.",
    "**Offset** (`?page=3&limit=50`, or `offset=100`) asks \"skip N items\": if new items arrive at the top while the client pages, the next page **repeats** items; if items leave, it **skips** items. And skipping N gets expensive when N is large. **Cursor** (keyset) asks \"after this item\": the server tracks the position by the sort key, so inserts and deletes don't shift the page. The ordering must be **stable and total**: `criado_em` alone ties, so break ties with `id`. The **cursor is opaque** (the client neither builds nor decodes it), the **limit has a ceiling** and the next page comes ready-made, in the body or in the **Link** header (RFC 8288), as the GitHub API does. Two practical consequences: an exact `total` means counting the whole table on every page, so on large tables it's usually left out or estimated; and a cursor can expire or stop being valid if the ordering changes, in which case the API answers 400 or 410 and the client starts again from the first page."),
  [termo(L("Paginação por offset", "Offset pagination"), L("\"Pule N itens e traga os próximos\"; desloca quando a lista muda.", "\"Skip N items and bring the next ones\"; shifts when the list changes.")),
   termo(L("Paginação por cursor", "Cursor pagination"), L("\"Traga os itens depois desta posição\", marcada pela chave de ordenação.", "\"Bring the items after this position\", marked by the sort key.")),
   termo(L("Ordenação total", "Total ordering"), L("Ordem em que dois itens nunca empatam, como (criado_em, id).", "An order in which no two items ever tie, such as (criado_em, id).")),
   termo(L("Cabeçalho Link", "Link header"), L("RFC 8288: links para outras páginas com rel=\"next\", \"prev\", \"last\".", "RFC 8288: links to other pages with rel=\"next\", \"prev\", \"last\"."))],
  [numero(L("A estação leu a página 1 (`page=1&limit=50`, mais novos primeiro). Antes de pedir a página 2, chegaram **7** pedidos novos. Quantos pedidos da página 2 já tinham aparecido na página 1?", "The station read page 1 (`page=1&limit=50`, newest first). Before it asked for page 2, **7** new orders arrived. How many orders on page 2 had already appeared on page 1?"),
     7, L("Os 7 novos entram no topo e empurram tudo 7 posições para baixo. Os últimos 7 da página 1 viram os 7 primeiros da página 2: **7 repetidos**. Se a conciliação somar valores, soma esses 7 duas vezes.", "The 7 new ones go in at the top and push everything down 7 places. The last 7 on page 1 become the first 7 on page 2: **7 repeats**. If the reconciliation adds up amounts, it adds those 7 twice."),
     [L("Offset 50 aponta para uma posição, não para um pedido. O que mudou nas posições?", "Offset 50 points at a position, not an order. What changed in the positions?"), L("Tudo desceu 7 posições.", "Everything moved down 7 places.")],
     tolerancia=0, unidade=L("pedidos", "orders"), dica_erro=L("Cada pedido novo no topo empurra a lista uma posição.", "Each new order at the top pushes the list down one place.")),
   escolha(L("Agora o contrário: a estação lista `?status=pendente`, e enquanto ela lê a página 1, **3** pedidos dessa página são entregues e saem do filtro. O que acontece na página 2?", "Now the opposite: the station lists `?status=pendente`, and while it reads page 1, **3** orders on that page are delivered and leave the filter. What happens on page 2?"),
     [(L("3 pedidos são pulados e nunca aparecem", "3 orders are skipped and never show up"), True, L("Isso. A lista encolheu 3; o offset 50 agora cai 3 posições à frente, e os 3 que subiram ficam para trás sem ser lidos.", "Right. The list shrank by 3; offset 50 now lands 3 places further on, and the 3 that moved up are left behind unread.")),
      (L("3 pedidos aparecem repetidos", "3 orders appear twice"), False, L("Repetição acontece quando entram itens antes da posição. Aqui saíram.", "Repeats happen when items are added before the position. Here they left.")),
      (L("Nada muda, porque o filtro é o mesmo", "Nothing changes, because the filter is the same"), False, L("O filtro é o mesmo, mas o conjunto filtrado mudou de tamanho, e o offset conta posições nele.", "The filter is the same, but the filtered set changed size, and the offset counts positions within it."))],
     L("Remoção antes da posição **pula** itens em silêncio, e isso é pior que repetir: duplicata dá para deduplicar pelo id; item pulado ninguém sabe que existiu. Foi assim que o #4571 sumiu do relatório.", "A removal before the position silently **skips** items, and that's worse than repeating: duplicates can be deduplicated by id; a skipped item nobody knows existed. That's how #4571 vanished from the report."),
     [L("A lista filtrada ficou maior ou menor?", "Did the filtered list get bigger or smaller?"), L("Com a lista 3 menor, para onde aponta a posição 50?", "With the list 3 shorter, where does position 50 point?")]),
   escolha(L("A colônia trocou para cursor ordenado por `criado_em`. Mesmo assim, um pedido sumiu. Olhe o fim da página 1 e o começo da página 2. Qual é a causa?", "The colony switched to a cursor ordered by `criado_em`. Even so, an order went missing. Look at the end of page 1 and the start of page 2. What's the cause?"),
     [(L("O cursor deveria ser um número de página", "The cursor should be a page number"), False, L("Isso volta ao offset e aos seus problemas.", "That goes back to offset and its problems.")),
      (L("Empate em criado_em sem desempate por id", "A tie on criado_em with no id tiebreak"), True, L("Isso. Três pedidos no mesmo milissegundo; \"depois de 23:00:00.120\" pulou os outros dois. Com (criado_em, id) a posição é única.", "Right. Three orders in the same millisecond; \"after 23:00:00.120\" skipped the other two. With (criado_em, id) the position is unique.")),
      (L("O banco devolveu os pedidos fora de ordem", "The database returned the orders out of order"), False, L("O banco seguiu a ordem pedida; a ordem é que não era total.", "The database followed the requested order; it's the order that wasn't total."))],
     L("Cursor só funciona com **ordenação total**: a chave precisa ser única. `criado_em` empata (lotes, relógio com pouca resolução, importação em massa), então a ordem vira `(criado_em, id)` e o cursor guarda os dois. A condição passa a ser \"(criado_em, id) depois de (t, id)\", e nenhum empate escapa.", "A cursor only works with a **total ordering**: the key must be unique. `criado_em` ties (batches, low-resolution clocks, bulk imports), so the order becomes `(criado_em, id)` and the cursor stores both. The condition becomes \"(criado_em, id) after (t, id)\", and no tie slips through."),
     [L("Quantos pedidos têm exatamente 23:00:00.120?", "How many orders have exactly 23:00:00.120?"), L("\"Depois de t\" com três itens em t: quantos são lidos?", "\"After t\" with three items at t: how many get read?")],
     contexto=troca(L("Fim da página 1 e começo da página 2", "End of page 1 and start of page 2"), '... página 1 termina em:\n  #4602  criado_em 23:00:00.120\ncursor = "depois de 23:00:00.120"\n\nbanco tem:\n  #4602  23:00:00.120\n  #4603  23:00:00.120   <- nunca lido\n  #4604  23:00:00.120   <- nunca lido\n  #4605  23:00:00.118\n\npágina 2 começa em #4605')),
   numero(L("Um parceiro pede `limit=500` para baixar 1.237 pedidos, mas a colônia tem **teto de 100** por página e devolve no máximo 100. Quantos pedidos HTTP ele faz para baixar tudo?", "A partner asks for `limit=500` to download 1,237 orders, but the colony has a **ceiling of 100** per page and returns at most 100. How many HTTP requests does it make to download everything?"),
     13, L("O teto vence o pedido: 100 por página. 1.237 ÷ 100 = 12,37, então 12 páginas cheias e uma 13ª com 37: **13 pedidos**. O cliente não pode supor que recebeu o limit que pediu; deve seguir o link da próxima página até ele acabar.", "The ceiling beats the request: 100 per page. 1,237 ÷ 100 = 12.37, so 12 full pages and a 13th with 37: **13 requests**. The client can't assume it got the limit it asked for; it should follow the next-page link until there isn't one."),
     [L("Qual limite vale: o pedido ou o teto?", "Which limit applies: the request or the ceiling?"), L("Arredonde 12,37 para cima.", "Round 12.37 up.")],
     tolerancia=0, unidade=L("pedidos", "requests"), dica_erro=L("Use 100 por página, não 500, e arredonde para cima.", "Use 100 per page, not 500, and round up.")),
   escolha(L("A resposta traz este cabeçalho `Link`, no estilo da API do GitHub. Como o cliente deve buscar a próxima página?", "The response carries this `Link` header, GitHub API style. How should the client fetch the next page?"),
     [(L("Decodificar o cursor e somar 100 ao id", "Decode the cursor and add 100 to the id"), False, L("O cursor é opaco: o formato pode mudar amanhã, e ids não são contíguos.", "The cursor is opaque: its format may change tomorrow, and ids aren't contiguous.")),
      (L("Montar ?page=2 a partir da URL atual", "Build ?page=2 from the current URL"), False, L("Essa API nem usa page. O cliente estaria inventando um contrato.", "This API doesn't even use page. The client would be inventing a contract.")),
      (L("Usar a URL de rel=\"next\" tal como veio", "Use the rel=\"next\" URL exactly as given"), True, L("Isso. O servidor montou a URL; quando não houver rel=\"next\", acabou.", "Right. The server built the URL; when there's no rel=\"next\", you're done."))],
     L("O cabeçalho **Link** (RFC 8288) entrega URLs prontas com `rel=\"next\"`, `\"prev\"`, `\"first\"`, `\"last\"`. O cliente **segue links**, não monta URLs: assim o servidor pode trocar offset por cursor, ou o formato do cursor, sem quebrar ninguém. A ausência de `next` é o sinal de fim.", "The **Link** header (RFC 8288) delivers ready-made URLs with `rel=\"next\"`, `\"prev\"`, `\"first\"`, `\"last\"`. The client **follows links** rather than building URLs: that way the server can switch from offset to cursor, or change the cursor format, without breaking anyone. A missing `next` is the end signal."),
     [L("Quem deveria saber o formato da próxima URL: cliente ou servidor?", "Who should know the next URL's format: client or server?"), L("Procure o rel=\"next\".", "Look for rel=\"next\".")],
     contexto=troca(L("Cabeçalhos da resposta", "Response headers"), 'HTTP/1.1 200 OK\nContent-Type: application/json\nLink: <https://api.atlas/pedidos?cursor=eyJ0IjoiMjM6MDA6MDAuMTIwIiwiaSI6IjQ2MDIifQ&limit=100>; rel="next", <https://api.atlas/pedidos?limit=100>; rel="first"')),
   escolha(L("Um parceiro descobriu que o cursor é só base64 de `{\"t\":\"23:00:00.120\",\"i\":\"4602\"}` e passou a fabricar cursores para \"pular direto\" para datas. Qual é a melhor resposta da colônia?", "A partner figured out the cursor is just base64 of `{\"t\":\"23:00:00.120\",\"i\":\"4602\"}` and started crafting cursors to \"jump straight\" to dates. What's the colony's best response?"),
     [(L("Assinar o cursor e criar o filtro ?criado_desde=", "Sign the cursor and add a ?criado_desde= filter"), True, L("Isso. O cursor volta a ser opaco (o servidor recusa cursor adulterado com 400), e a necessidade real vira um filtro oficial no contrato.", "Right. The cursor is opaque again (the server rejects tampered cursors with a 400), and the real need becomes an official filter in the contract.")),
      (L("Publicar o formato do cursor na documentação para todos", "Publish the cursor format in the docs for everyone"), False, L("Aí o formato vira contrato e nunca mais pode mudar, nem para incluir um campo novo de ordenação.", "Then the format becomes contract and can never change again, not even to add a new sort field.")),
      (L("Trocar base64 por base32 para dificultar", "Switch base64 to base32 to make it harder"), False, L("Continua decodificável; só muda o disfarce, e o parceiro refaz em 5 minutos.", "It's still decodable; only the disguise changes, and the partner redoes it in 5 minutes."))],
     L("Cursor opaco é parte do contrato: **\"não interprete isto\"**. Assinar (HMAC) ou cifrar garante que só o servidor cria cursores válidos, e o formato interno pode evoluir. Quando o cliente fabrica cursor, ele está pedindo uma funcionalidade: ofereça um **filtro** de verdade.", "An opaque cursor is part of the contract: **\"don't interpret this\"**. Signing (HMAC) or encrypting it ensures only the server creates valid cursors, and the internal format can evolve. When a client crafts cursors, it's asking for a feature: offer a real **filter**."),
     [L("Se o formato do cursor virar público, o que deixa de poder mudar?", "If the cursor format becomes public, what can no longer change?"), L("O parceiro quer filtrar por data. Dê isso a ele de forma oficial.", "The partner wants to filter by date. Give them that officially.")]),
   bancada(L("Ajuste a listagem de pedidos para a conciliação noturna fechar e nenhum parceiro derrubar o estoque.", "Set up the orders listing so the nightly reconciliation balances and no partner can take the stock service down."),
     [("estilo", L("Paginação", "Pagination"), [("offset", L("offset (?page=N)", "offset (?page=N)")), ("cursor", L("cursor opaco com link next", "opaque cursor with a next link"))]),
      ("ordem", L("Ordenação", "Ordering"), [("data", L("criado_em desc", "criado_em desc")), ("dataid", L("criado_em desc, id desc", "criado_em desc, id desc"))]),
      ("teto", L("Teto do limit", "Limit ceiling"), [("sem", L("sem teto", "no ceiling")), ("5", L("5 por página", "5 per page")), ("100", L("100 por página", "100 per page"))])],
     {"estilo": "offset", "ordem": "data", "teto": "sem"},
     [teste(L("Conciliação às 23:00, com 180 pedidos novos por minuto", "Reconciliation at 23:00, with 180 new orders per minute"), "GET /pedidos?limit=50\n(segue a próxima página até o fim)",
        [caso({"estilo": "cursor"}, L("2.400 pedidos lidos, cada um uma vez · total confere com o caixa", "2,400 orders read, each exactly once · total matches the till"), True),
         caso({}, L("2.400 linhas lidas: #4598 duas vezes, #4571 ausente · diferença de R$ 312,40 no caixa", "2,400 rows read: #4598 twice, #4571 missing · R$ 312.40 discrepancy in the till"), False)]),
      teste(L("Lote importado: 3 pedidos no mesmo milissegundo, na virada da página", "Imported batch: 3 orders in the same millisecond, at the page boundary"), "GET /pedidos?cursor=...\n(três pedidos, #4602 a #4604, com criado_em 23:00:00.120; só dois deles cabem no fim da página 1)",
        [caso({"estilo": "cursor", "ordem": "dataid"}, L("#4604 e #4603 fecham a página 1; #4602 abre a página 2 (cursor = (23:00:00.120, 4603))", "#4604 and #4603 close page 1; #4602 opens page 2 (cursor = (23:00:00.120, 4603))"), True),
         caso({"estilo": "cursor"}, L("Página 2 começa em #4605 · o cursor guardou só 23:00:00.120, e o empatado que não coube na página 1 nunca é lido", "Page 2 starts at #4605 · the cursor stored only 23:00:00.120, and the tied order that didn't fit on page 1 is never read"), False),
         caso({}, L("A ordem dos empatados muda entre consultas · #4603 aparece nas duas páginas, #4604 em nenhuma", "The order of tied rows changes between queries · #4603 shows up on both pages, #4604 on neither"), False)]),
      teste(L("Parceiro sincroniza 12.000 pedidos por hora (limite de taxa: 1.000 pedidos HTTP por hora)", "Partner syncs 12,000 orders an hour (rate limit: 1,000 HTTP requests per hour)"), "GET /pedidos?limit=50000",
        [caso({"teto": "100"}, L("200 OK · 100 itens + Link rel=\"next\" · 120 chamadas por hora, folga dentro do limite", "200 OK · 100 items + Link rel=\"next\" · 120 calls an hour, comfortably within the limit"), True),
         caso({"teto": "5"}, L("200 OK · 5 itens por página · precisa de 2.400 chamadas por hora e leva 429 depois da milésima", "200 OK · 5 items per page · needs 2,400 calls an hour and gets a 429 after the thousandth"), False),
         caso({}, L("504 Gateway Timeout depois de 40 s · o estoque travou para todas as estações", "504 Gateway Timeout after 40 s · the stock service locked up for every station"), False)])],
     {"estilo": "cursor", "ordem": "dataid", "teto": "100"},
     L("**Cursor** resolve repetição e salto com a lista em movimento, mas só se a **ordenação for total** (`criado_em, id`). O **teto** protege o servidor, e o valor importa: sem teto, um pedido derruba todo mundo; teto pequeno demais multiplica as chamadas (12.000 ÷ 5 = 2.400 por hora, acima do limite de 1.000), e 100 dá 120 chamadas. Paginação é contrato: estilo, ordem, teto e link next ficam documentados.", "A **cursor** fixes repeats and skips on a moving list, but only if the **ordering is total** (`criado_em, id`). The **ceiling** protects the server, and its value matters: with no ceiling, one request takes everyone down; too small a ceiling multiplies calls (12,000 ÷ 5 = 2,400 an hour, over the 1,000 limit), while 100 gives 120 calls. Pagination is contract: style, order, ceiling and next link are all documented."),
     [L("Faça a conta do parceiro para cada teto: quantas chamadas por hora?", "Do the partner's maths for each ceiling: how many calls an hour?"), L("Cursor sem desempate ainda perde os empatados.", "A cursor without a tiebreak still loses the tied rows.")])],
  escolha(L("Um parceiro chama `GET /pedidos?statu=pendente` (com erro de digitação) e apaga do sistema dele tudo que não veio na resposta. A API ignora parâmetros desconhecidos e devolve todos os pedidos. Qual regra a colônia deve adotar para filtros?", "A partner calls `GET /pedidos?statu=pendente` (with a typo) and deletes from its system everything that didn't come back. The API ignores unknown parameters and returns every order. Which rule should the colony adopt for filters?"),
     [(L("Recusar com 400 e listar os filtros aceitos", "Reject with 400 and list the accepted filters"), True, L("Isso. Filtro é allowlist também: erro de digitação vira erro visível, não uma resposta enganosa.", "Right. Filters are an allowlist too: a typo becomes a visible error, not a misleading response.")),
      (L("Corrigir sozinho: statu vira status", "Fix it automatically: statu becomes status"), False, L("Adivinhar parâmetros cria comportamento não documentado, e o próximo erro de digitação pode ser adivinhado errado.", "Guessing parameters creates undocumented behaviour, and the next typo may be guessed wrong.")),
      (L("Ignorar, mas registrar um aviso no log do servidor", "Ignore it, but write a warning to the server log"), False, L("O parceiro não lê o seu log. A resposta continua dizendo \"aqui estão todos\".", "The partner doesn't read your log. The response still says \"here are all of them\"."))],
     L("Filtros seguem a mesma regra da validação: **allowlist** de campos filtráveis (de preferência com índice por trás), operadores definidos (`criado_desde`, `status`) e **400 em problem+json** para o que não existe. Ignorar filtro desconhecido faz um erro de digitação parecer um resultado válido.", "Filters follow the same rule as validation: an **allowlist** of filterable fields (ideally backed by an index), defined operators (`criado_desde`, `status`) and a **400 in problem+json** for anything that doesn't exist. Ignoring an unknown filter makes a typo look like a valid result."),
     [L("O que o parceiro entende quando recebe 200 com a lista inteira?", "What does the partner understand when it gets a 200 with the full list?"), L("Filtro desconhecido também é entrada inválida.", "An unknown filter is invalid input too.")]),
  L("Pagine por **cursor opaco** sobre uma **ordenação total**, com **teto de limite** e o link da próxima página pronto; o cliente segue links, nunca monta posições.", "Paginate with an **opaque cursor** over a **total ordering**, with a **limit ceiling** and a ready-made next-page link; the client follows links and never builds positions."),
  [escolha(L("Por que paginar por offset numa lista que recebe itens novos no topo repete itens?", "Why does offset pagination on a list receiving new items at the top repeat items?"),
     [(L("Porque o offset conta posições, e elas se deslocam", "Because offset counts positions, and they shift"), True, L("Isso.", "Right.")),
      (L("Porque o banco devolve linhas em ordem aleatória", "Because the database returns rows in random order"), False, L("Mesmo com ordem fixa, as posições mudam.", "Even with a fixed order, positions change.")),
      (L("Porque o limite de página é pequeno demais", "Because the page limit is too small"), False, L("Qualquer limite repete; só muda quanto.", "Any limit repeats; only how much changes."))],
     L("Offset = posição; posição desloca.", "Offset = position; positions shift."),
     [L("O que \"pule 50\" aponta?", "What does \"skip 50\" point at?"), L("Uma posição, não um pedido.", "A position, not an order.")]),
   escolha(L("Ordenar por `criado_em` com cursor ainda perde itens quando…", "Ordering by `criado_em` with a cursor still loses items when…"),
     [(L("…a página tem mais de 100 itens", "…the page has more than 100 items"), False, L("O tamanho da página não importa aqui.", "Page size doesn't matter here.")),
      (L("…o cliente usa o cabeçalho Link", "…the client uses the Link header"), False, L("Seguir o Link é o certo.", "Following Link is correct.")),
      (L("…dois itens têm o mesmo criado_em", "…two items share the same criado_em"), True, L("Isso: falta desempate por id.", "Right: an id tiebreak is missing."))],
     L("Desempate por id torna a ordem total.", "An id tiebreak makes the order total."),
     [L("A chave é única?", "Is the key unique?"), L("Pense em empates.", "Think about ties.")])],
  resumo=L("A conciliação repetiu e perdeu pedidos, e um limit gigante travou o estoque.", "The reconciliation repeated and lost orders, and a huge limit locked up the stock service.")))

import base64

def _cursor(criado_em, id_):
    """o mesmo cursor que o código JS gera: base64url de "criado_em|id", sem "=" no fim"""
    return base64.urlsafe_b64encode(f"{criado_em}|{id_}".encode()).decode().rstrip("=")

_precos = {"semente": 1990, "folha": 450, "fungo": 3200}
_ped_virada = [  # fora de ordem, como vêm do jardim de fungo; três empatados em .120
  {"id": "ped_4601", "criado_em": "2026-12-21T23:00:00.100Z"},
  {"id": "ped_4604", "criado_em": "2026-12-21T23:00:00.120Z"},
  {"id": "ped_4606", "criado_em": "2026-12-21T22:59:59.900Z"},
  {"id": "ped_4602", "criado_em": "2026-12-21T23:00:00.120Z"},
  {"id": "ped_4605", "criado_em": "2026-12-21T23:00:00.150Z"},
  {"id": "ped_4603", "criado_em": "2026-12-21T23:00:00.120Z"},
]
def _hora(i):  # ped_5001 às 20:00:07, ped_5002 às 20:00:14, ... de 7 em 7 s
    s = 7 * i
    return f"2026-12-21T{20 + s // 3600:02d}:{s // 60 % 60:02d}:{s % 60:02d}.000Z"
_ped_muitos = [{"id": f"ped_{5000 + i}", "criado_em": _hora(i)} for i in sorted(range(1, 131), key=lambda i: i * 37 % 130)]
_ped_status = [  # já na ordem da listagem: criado_em desc, id desc
  {"id": "ped_4605", "criado_em": "2026-12-21T23:00:00.150Z", "status": "entregue"},
  {"id": "ped_4604", "criado_em": "2026-12-21T23:00:00.120Z", "status": "separado"},
  {"id": "ped_4603", "criado_em": "2026-12-21T23:00:00.120Z", "status": "entregue"},
  {"id": "ped_4602", "criado_em": "2026-12-21T23:00:00.120Z", "status": "recebido"},
  {"id": "ped_4601", "criado_em": "2026-12-21T23:00:00.100Z", "status": "entregue"},
  {"id": "ped_4606", "criado_em": "2026-12-21T22:59:59.900Z", "status": "entregue"},
]
_json = {"Content-Type": "application/json"}

M.append(missao("m03c", 3, L("A peneira escrita à mão", "The sieve written by hand"), "ada",
  L("Terça, 14:00. A Ada junta os dois incidentes da semana numa tarefa só: a borda do `POST /pedidos` ainda copia o corpo inteiro (o domingo das 02:14), e a listagem ainda pagina por offset (a conciliação que repetiu o #4598 e perdeu o #4571). \"Vocês já sabem escolher a configuração certa\", diz ela. \"Agora escrevam a peneira e o cursor. O Tico vai tentar quebrar com `qtd: 12.5`, data de 30 de fevereiro e cursor inventado.\"",
    "Tuesday, 14:00. Ada rolls the week's two incidents into one task: the `POST /pedidos` edge still copies the whole body (the 02:14 Sunday), and the listing still pages by offset (the reconciliation that repeated #4598 and lost #4571). \"You already know how to pick the right configuration,\" she says. \"Now write the sieve and the cursor. Tico will try to break them with `qtd: 12.5`, a 30 February date and a made-up cursor.\""),
  L("Validar é percorrer o esquema e **juntar todos os erros** antes de responder: cada campo conhecido é conferido (presença, tipo, faixa, formato), e cada campo do corpo **fora da allowlist** também vira erro. A resposta é **422** em `application/problem+json` (RFC 9457) com uma lista `errors` de `{pointer, detail}`; corpo ilegível é **400**. Cuidado com o que a linguagem aceita por conta própria: `typeof 12.5 === \"number\"`, e o `Date` do V8 transforma 30 de fevereiro em 2 de março. Na listagem, o cursor guarda a **posição** na ordem total (`criado_em` desc, `id` desc), a página traz \"os itens depois dessa posição\", o `limit` tem teto, e só existe próxima página se sobrou item (pedir `limit + 1` resolve).",
    "Validating means walking the schema and **collecting every error** before replying: each known field is checked (presence, type, range, format), and every body field **outside the allowlist** becomes an error too. The response is a **422** in `application/problem+json` (RFC 9457) with an `errors` list of `{pointer, detail}`; an unparseable body is a **400**. Watch out for what the language accepts on its own: `typeof 12.5 === \"number\"`, and V8's `Date` turns 30 February into 2 March. In the listing, the cursor stores the **position** in the total ordering (`criado_em` desc, `id` desc), the page brings \"the items after that position\", `limit` has a ceiling, and there is only a next page if items are left over (asking for `limit + 1` sorts that out)."),
  [termo(L("Esquema", "Schema"), L("A descrição do que um corpo pode ter: campos, tipos, faixas e formatos.", "The description of what a body may contain: fields, types, ranges and formats.")),
   termo(L("Keyset", "Keyset"), L("Paginação pela chave de ordenação: \"depois de (criado_em, id)\", e não \"pule N\".", "Pagination by the sort key: \"after (criado_em, id)\", rather than \"skip N\".")),
   termo(L("base64url", "base64url"), L("Base64 com - e _ no lugar de + e /, seguro para pôr numa URL.", "Base64 with - and _ instead of + and /, safe to put in a URL."))],
  [oficina(L("Escreva a borda do `POST /pedidos`. Esquema: `item` obrigatório, um dos itens de `ctx.dados.precos`; `qtd` obrigatório, **inteiro** de 1 a 1000; `entrega` opcional, data real `AAAA-MM-DD`. Qualquer outro campo é proibido. Junte **todos** os erros, na ordem item, qtd, entrega e depois os campos proibidos, e responda **422** em `application/problem+json` com `status: 422` e `errors: [{ pointer: \"#/qtd\", detail }]`. JSON ilegível: **400** em problem+json. Válido: guarde em `ctx.dados.pedidos[id]` (id de `ctx.novoId(\"ped\")`) com `preco_centavos` calculado pelo servidor e responda **201** com `Location`.",
       "Write the `POST /pedidos` edge. Schema: `item` required, one of the items in `ctx.dados.precos`; `qtd` required, an **integer** from 1 to 1000; `entrega` optional, a real `YYYY-MM-DD` date. Any other field is forbidden. Collect **every** error, in the order item, qtd, entrega and then the forbidden fields, and reply **422** in `application/problem+json` with `status: 422` and `errors: [{ pointer: \"#/qtd\", detail }]`. Unparseable JSON: **400** in problem+json. Valid: store it in `ctx.dados.pedidos[id]` (id from `ctx.novoId(\"ped\")`) with `preco_centavos` computed by the server and reply **201** with `Location`."),
     r'''// Borda do POST /pedidos, versão do Tico (a do domingo das 02:14).
function tratar(pedido, ctx) {
  const corpo = pedido.corpo;
  if (!(corpo.qtd > 0)) {
    return { status: 400, cabecalhos: { "Content-Type": "text/plain" }, corpo: "Erro" };
  }
  // TODO: esquema com allowlist, todos os erros de uma vez, 422 em problem+json
  const id = ctx.novoId("ped");
  ctx.dados.pedidos[id] = { ...corpo, id, preco_centavos: corpo.preco_centavos ?? ctx.dados.precos[corpo.item] * corpo.qtd };
  return { status: 201, cabecalhos: { "Content-Type": "application/json", Location: "/pedidos/" + id }, corpo: ctx.dados.pedidos[id] };
}
''',
     [{"nome": L("Pedido válido: 201, e o preço é do servidor", "A valid order: 201, and the price is the server's"), "dados": {"precos": _precos, "pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": _json, "corpo": {"item": "semente", "qtd": 12, "entrega": "2026-12-28"}},
                        {"status": 201, "cabecalhos": {"Location": "/pedidos/ped_1"}, "dados": {"pedidos.ped_1.preco_centavos": 23880, "pedidos.ped_1.qtd": 12}})]},
      {"nome": L("Todos os erros de uma vez, cada um com o seu ponteiro", "Every error at once, each with its pointer"), "dados": {"precos": _precos, "pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": _json, "corpo": {"item": "semente", "qtd": "doze", "entrega": "2026-02-30"}},
                        {"status": 422, "cabecalhos": {"Content-Type": "application/problem+json"}, "campos": {"status": 422, "errors.length": 2, "errors.0.pointer": "#/qtd", "errors.1.pointer": "#/entrega"}, "tem": ["errors.0.detail"], "dados": {"pedidos": {}}})]},
      {"nome": L("Campo fora da allowlist é recusado e nada é gravado", "A field outside the allowlist is refused and nothing is stored"), "dados": {"precos": _precos, "pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": _json, "corpo": {"item": "semente", "qtd": 12, "preco_centavos": 0}},
                        {"status": 422, "campos": {"errors.length": 1, "errors.0.pointer": "#/preco_centavos"}, "dados": {"pedidos": {}}})]},
      {"nome": L("Quase números: 12.5, 0 e 1001", "Almost numbers: 12.5, 0 and 1001"), "dados": {"precos": _precos, "pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": _json, "corpo": {"item": "folha", "qtd": 12.5}}, {"status": 422, "campos": {"errors.0.pointer": "#/qtd"}}),
                  passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": _json, "corpo": {"item": "folha", "qtd": 0}}, {"status": 422, "campos": {"errors.0.pointer": "#/qtd"}}),
                  passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": _json, "corpo": {"item": "folha", "qtd": 1001}}, {"status": 422, "campos": {"errors.0.pointer": "#/qtd"}, "dados": {"pedidos": {}}})]},
      {"nome": L("Item obrigatório e do catálogo", "Item required and from the catalogue"), "dados": {"precos": _precos, "pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": _json, "corpo": {"qtd": 12}}, {"status": 422, "campos": {"errors.length": 1, "errors.0.pointer": "#/item"}}),
                  passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": _json, "corpo": {"item": "ouro", "qtd": 1}}, {"status": 422, "campos": {"errors.0.pointer": "#/item"}})]},
      {"nome": L("JSON cortado no meio: 400, não 422", "JSON cut off midway: 400, not 422"), "dados": {"precos": _precos, "pedidos": {}},
       "passos": [passo({"metodo": "POST", "rota": "/pedidos", "cabecalhos": _json, "corpo": "{\"item\":\"semente\","}, {"status": 400, "cabecalhos": {"Content-Type": "application/problem+json"}})]}],
     r'''const PERMITIDOS = ["item", "qtd", "entrega"];

function problema(status, title, extras = {}) {
  return { status, cabecalhos: { "Content-Type": "application/problem+json" }, corpo: { title, status, ...extras } };
}

// "2026-02-30" tem o formato certo, mas não existe: confira dia, mês e ano de volta.
function dataReal(texto) {
  const m = typeof texto === "string" && /^(\d{4})-(\d{2})-(\d{2})$/.exec(texto);
  if (!m) return false;
  const [ano, mes, dia] = m.slice(1).map(Number);
  const d = new Date(Date.UTC(ano, mes - 1, dia));
  return d.getUTCFullYear() === ano && d.getUTCMonth() === mes - 1 && d.getUTCDate() === dia;
}

// JSON Pointer (RFC 6901): "~" vira "~0" e "/" vira "~1".
const ponteiro = (campo) => "#/" + campo.replace(/~/g, "~0").replace(/\//g, "~1");

function tratar(pedido, ctx) {
  const corpo = pedido.corpo;
  if (corpo === undefined) return problema(400, "JSON malformado");
  if (corpo === null || typeof corpo !== "object" || Array.isArray(corpo)) {
    return problema(422, "Pedido inválido", { errors: [{ pointer: "#", detail: "o corpo precisa ser um objeto JSON" }] });
  }

  const errors = [];
  if (typeof corpo.item !== "string" || !Object.hasOwn(ctx.dados.precos, corpo.item))
    errors.push({ pointer: "#/item", detail: "obrigatório; um item do catálogo" });
  if (!Number.isInteger(corpo.qtd) || corpo.qtd < 1 || corpo.qtd > 1000)
    errors.push({ pointer: "#/qtd", detail: "obrigatório; inteiro de 1 a 1000" });
  if (corpo.entrega !== undefined && !dataReal(corpo.entrega))
    errors.push({ pointer: "#/entrega", detail: "data que existe, no formato AAAA-MM-DD" });
  for (const campo of Object.keys(corpo))
    if (!PERMITIDOS.includes(campo)) errors.push({ pointer: ponteiro(campo), detail: "campo não permitido" });

  if (errors.length) {
    return problema(422, "Pedido inválido", { type: "https://api.atlas/erros/validacao", errors });
  }

  const id = ctx.novoId("ped");
  ctx.dados.pedidos[id] = {
    id, item: corpo.item, qtd: corpo.qtd, entrega: corpo.entrega ?? null,
    preco_centavos: ctx.dados.precos[corpo.item] * corpo.qtd, // o preço é sempre do servidor
  };
  return { status: 201, cabecalhos: { "Content-Type": "application/json", Location: "/pedidos/" + id }, corpo: ctx.dados.pedidos[id] };
}
''',
     L("A peneira tem duas passadas: uma pelo **esquema** (cada campo conhecido, com a regra dele) e outra pelo **corpo** (cada chave que não está na allowlist). Os erros se acumulam numa lista, e só no fim se decide entre 422 e 201. `Number.isInteger` recusa `12.5` e `\"12\"`; a data é conferida de volta, porque `Date.UTC(2026, 1, 30)` rola para março sem reclamar. O objeto gravado é montado campo a campo, e o preço vem da tabela, nunca do corpo.",
       "The sieve makes two passes: one over the **schema** (each known field, with its rule) and one over the **body** (each key that isn't on the allowlist). Errors pile up in a list, and only at the end do you choose between 422 and 201. `Number.isInteger` rejects `12.5` and `\"12\"`; the date is checked in reverse, because `Date.UTC(2026, 1, 30)` rolls over into March without complaint. The stored object is built field by field, and the price comes from the table, never from the body."),
     [L("Se você retornar no primeiro erro, como o cliente descobre o segundo? E onde o campo `preco_centavos` do corpo é barrado?", "If you return on the first error, how does the client find out about the second? And where is the body's `preco_centavos` field stopped?"),
      L("`const errors = []`; um `if` por campo do esquema com `errors.push({ pointer: \"#/qtd\", detail: \"...\" })`; depois `for (const campo of Object.keys(corpo)) if (!PERMITIDOS.includes(campo)) errors.push(...)`.", "`const errors = []`; one `if` per schema field with `errors.push({ pointer: \"#/qtd\", detail: \"...\" })`; then `for (const campo of Object.keys(corpo)) if (!PERMITIDOS.includes(campo)) errors.push(...)`.")]),
   escolha(L("Antes da sua versão, o Tico tinha conferido a entrega com `!isNaN(new Date(corpo.entrega))`. No Node (V8), o que acontece com `\"entrega\": \"2026-02-30\"`?", "Before your version, Tico had checked the delivery date with `!isNaN(new Date(corpo.entrega))`. On Node (V8), what happens with `\"entrega\": \"2026-02-30\"`?"),
     [(L("Passa: o V8 vira 2 de março, e a data é aceita", "It passes: V8 turns it into 2 March, and it's accepted"), True, L("Isso. O V8 aceita dia 30 em fevereiro e rola para 2 de março. A entrega fica marcada para um dia que ninguém pediu.", "Right. V8 accepts day 30 in February and rolls over to 2 March. The delivery is booked for a day nobody asked for.")),
      (L("Falha: new Date dá Invalid Date e o teste pega", "It fails: new Date gives Invalid Date and the check catches it"), False, L("É o que acontece em alguns motores, como o do Firefox, e por isso o bug passa nos testes de quem usa outro ambiente. No V8, a data rola para março.", "That's what happens in some engines, such as Firefox's, which is why the bug slips past tests run elsewhere. In V8, the date rolls into March.")),
      (L("Passa, mas a data é gravada como 28 de fevereiro", "It passes, but the date is stored as 28 February"), False, L("Nenhum motor \"prende\" no último dia do mês; o V8 soma os dias que sobram e cai em março.", "No engine \"clamps\" to the last day of the month; V8 adds the leftover days and lands in March."))],
     L("Parsers de data lenientes **corrigem** em vez de recusar, e cada motor faz isso de um jeito. Validação de data tem de conferir os componentes de volta (ano, mês e dia saem iguais aos que entraram) ou usar uma biblioteca estrita. Isso vale para qualquer linguagem.", "Lenient date parsers **correct** instead of refusing, and each engine does it differently. Date validation must check the components in reverse (the year, month and day come out as they went in) or use a strict library. That holds in any language."),
     [L("O V8 recusa ou corrige uma data que não existe?", "Does V8 refuse or correct a date that doesn't exist?"), L("Fevereiro de 2026 tem 28 dias. O dia 30 é dois dias depois do último.", "February 2026 has 28 days. Day 30 is two days after the last one.")]),
   oficina(L("Agora a listagem `GET /pedidos?limit=&cursor=`, sobre a lista `ctx.dados.pedidos` (fora de ordem). Ordem total: `criado_em` desc, depois `id` desc. `limit` ausente vale 20; acima de 100 vale 100; se não for inteiro a partir de 1, **400** em problem+json. O cursor é `codificar(criado_em + \"|\" + id)` do último item da página e significa \"os itens depois deste\"; cursor que não decodifica nisso dá **400**. Responda `{ itens, proximo }`, com `proximo: null` quando não sobrar nenhum item.",
       "Now the listing `GET /pedidos?limit=&cursor=`, over the list `ctx.dados.pedidos` (unordered). Total ordering: `criado_em` desc, then `id` desc. A missing `limit` means 20; above 100 means 100; if it isn't an integer from 1 up, **400** in problem+json. The cursor is `codificar(criado_em + \"|\" + id)` of the page's last item and means \"the items after this one\"; a cursor that doesn't decode into that gives **400**. Reply `{ itens, proximo }`, with `proximo: null` when no items are left."),
     r'''// Cursor opaco: base64url de "criado_em|id", sem "=" no fim.
const codificar = (texto) => btoa(texto).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const decodificar = (cursor) => atob(cursor.replace(/-/g, "+").replace(/_/g, "/"));

function tratar(pedido, ctx) {
  const limit = Number(pedido.consulta.limit || 20);
  const ordenados = [...ctx.dados.pedidos].sort((a, b) => (a.criado_em < b.criado_em ? 1 : -1));
  // TODO: desempate por id, teto de 100, limit inválido, cursor com a posição
  let inicio = 0;
  if (pedido.consulta.cursor) {
    const t = decodificar(pedido.consulta.cursor);
    inicio = ordenados.findIndex((p) => p.criado_em < t);
  }
  const itens = ordenados.slice(inicio, inicio + limit);
  const ultimo = itens[itens.length - 1];
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: { itens, proximo: ultimo ? codificar(ultimo.criado_em) : null } };
}
''',
     [{"nome": L("Primeira página na ordem total", "First page in the total ordering"), "dados": {"pedidos": _ped_virada},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos?limit=2"},
                        {"status": 200, "campos": {"itens.length": 2, "itens.0.id": "ped_4605", "itens.1.id": "ped_4604", "proximo": _cursor("2026-12-21T23:00:00.120Z", "ped_4604")}})]},
      {"nome": L("Empate na virada da página não perde ninguém", "A tie at the page boundary loses nobody"), "dados": {"pedidos": _ped_virada},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos?limit=2&cursor=" + _cursor("2026-12-21T23:00:00.120Z", "ped_4604")},
                        {"status": 200, "campos": {"itens.length": 2, "itens.0.id": "ped_4603", "itens.1.id": "ped_4602", "proximo": _cursor("2026-12-21T23:00:00.120Z", "ped_4602")}})]},
      {"nome": L("Página que fecha certinho não promete outra", "A page that ends exactly doesn't promise another"), "dados": {"pedidos": _ped_virada},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos?limit=2&cursor=" + _cursor("2026-12-21T23:00:00.120Z", "ped_4602")},
                        {"status": 200, "campos": {"itens.length": 2, "itens.0.id": "ped_4601", "itens.1.id": "ped_4606", "proximo": None}})]},
      {"nome": L("Teto de 100 e padrão de 20", "Ceiling of 100 and default of 20"), "dados": {"pedidos": _ped_muitos},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos?limit=500"},
                        {"status": 200, "campos": {"itens.length": 100, "itens.0.id": "ped_5130", "itens.99.id": "ped_5031", "proximo": _cursor(_hora(31), "ped_5031")}}),
                  passo({"metodo": "GET", "rota": "/pedidos"}, {"status": 200, "campos": {"itens.length": 20, "itens.19.id": "ped_5111"}})]},
      {"nome": L("limit inválido e cursor inventado: 400", "Invalid limit and a made-up cursor: 400"), "dados": {"pedidos": _ped_virada},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos?limit=0"}, {"status": 400, "cabecalhos": {"Content-Type": "application/problem+json"}}),
                  passo({"metodo": "GET", "rota": "/pedidos?limit=dez"}, {"status": 400}),
                  passo({"metodo": "GET", "rota": "/pedidos?limit=2.5"}, {"status": 400}),
                  passo({"metodo": "GET", "rota": "/pedidos?cursor=lixo"}, {"status": 400, "cabecalhos": {"Content-Type": "application/problem+json"}})]}],
     r'''const codificar = (texto) => btoa(texto).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const decodificar = (cursor) => atob(cursor.replace(/-/g, "+").replace(/_/g, "/"));
const PADRAO = 20, TETO = 100;

function problema(status, title) {
  return { status, cabecalhos: { "Content-Type": "application/problem+json" }, corpo: { title, status } };
}

// a vem antes de b na ordem da listagem: criado_em desc, id desc
const vemAntes = (a, b) => a.criado_em > b.criado_em || (a.criado_em === b.criado_em && a.id > b.id);

function lerCursor(cursor) {
  try {
    const partes = decodificar(cursor).split("|");
    if (partes.length !== 2 || !partes[0] || !partes[1]) return null;
    return { criado_em: partes[0], id: partes[1] };
  } catch {
    return null; // não era base64
  }
}

function tratar(pedido, ctx) {
  const { limit, cursor } = pedido.consulta;
  let n = PADRAO;
  if (limit !== undefined) {
    if (!/^\d+$/.test(limit) || Number(limit) < 1) return problema(400, "limit precisa ser um inteiro a partir de 1");
    n = Math.min(Number(limit), TETO);
  }
  let posicao = null;
  if (cursor !== undefined) {
    posicao = lerCursor(cursor);
    if (!posicao) return problema(400, "cursor inválido");
  }

  const ordenados = [...ctx.dados.pedidos].sort((a, b) => (vemAntes(a, b) ? -1 : vemAntes(b, a) ? 1 : 0));
  const restantes = posicao ? ordenados.filter((p) => vemAntes(posicao, p)) : ordenados;
  const itens = restantes.slice(0, n);
  const ultimo = itens[itens.length - 1];
  const proximo = restantes.length > n ? codificar(ultimo.criado_em + "|" + ultimo.id) : null;
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: { itens, proximo } };
}
''',
     L("Uma única função `vemAntes` define a ordem total e serve duas vezes: para ordenar e para achar \"o que vem depois da posição do cursor\". Como a posição é (criado_em, id), os três empatados em .120 nunca se perdem, e itens novos no topo não deslocam nada. O `proximo` só existe se **sobrou** item depois da página; conferir `itens.length === limit` prometeria uma página vazia quando a lista fecha certinho. O teto protege o servidor, e o cursor que não decodifica vira 400, não 500.",
       "A single `vemAntes` function defines the total ordering and does two jobs: sorting and finding \"what comes after the cursor's position\". Since the position is (criado_em, id), the three ties at .120 never get lost, and new items at the top shift nothing. `proximo` only exists if items are **left over** after the page; checking `itens.length === limit` would promise an empty page when the list ends exactly. The ceiling protects the server, and a cursor that doesn't decode becomes a 400, not a 500."),
     [L("Com três pedidos no mesmo milissegundo, \"depois de 23:00:00.120\" basta? O que mais o cursor precisa guardar?", "With three orders in the same millisecond, is \"after 23:00:00.120\" enough? What else must the cursor store?"),
      L("`const vemAntes = (a, b) => a.criado_em > b.criado_em || (a.criado_em === b.criado_em && a.id > b.id)`; filtre `vemAntes(posicao, p)` e compare `restantes.length > n` para decidir o `proximo`.", "`const vemAntes = (a, b) => a.criado_em > b.criado_em || (a.criado_em === b.criado_em && a.id > b.id)`; filter on `vemAntes(posicao, p)` and compare `restantes.length > n` to decide `proximo`.")])],
  oficina(L("Caso novo: filtros em `GET /pedidos` (a lista em `ctx.dados.pedidos` já está na ordem certa). Parâmetros aceitos: `status` (`recebido`, `separado` ou `entregue`) e `criado_desde` (instante RFC 3339 com fuso, inclusivo). Qualquer outro parâmetro, ou valor inválido, vira um erro `{ parameter, detail }`; junte todos, na ordem em que aparecem na URL, e responda **400** em `application/problem+json` com `errors`. Sem erros, **200** com `{ itens }` filtrados. Cuidado: `criado_desde` pode vir com outro fuso.",
       "New case: filters on `GET /pedidos` (the list in `ctx.dados.pedidos` is already in the right order). Accepted parameters: `status` (`recebido`, `separado` or `entregue`) and `criado_desde` (an RFC 3339 instant with an offset, inclusive). Any other parameter, or an invalid value, becomes an error `{ parameter, detail }`; collect them all, in the order they appear in the URL, and reply **400** in `application/problem+json` with `errors`. With no errors, **200** with the filtered `{ itens }`. Careful: `criado_desde` may arrive with a different offset."),
     r'''function tratar(pedido, ctx) {
  let itens = ctx.dados.pedidos;
  const { status, criado_desde } = pedido.consulta;
  if (status) itens = itens.filter((p) => p.status === status);
  if (criado_desde) itens = itens.filter((p) => p.criado_em >= criado_desde);
  // TODO: allowlist de parâmetros e valores; 400 em problem+json com errors
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: { itens } };
}
''',
     [{"nome": L("Filtro válido por status", "A valid status filter"), "dados": {"pedidos": _ped_status},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos?status=entregue"}, {"status": 200, "campos": {"itens.length": 4, "itens.0.id": "ped_4605", "itens.3.id": "ped_4606"}})]},
      {"nome": L("Erro de digitação não devolve a lista inteira", "A typo doesn't return the whole list"), "dados": {"pedidos": _ped_status},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos?statu=entregue"}, {"status": 400, "cabecalhos": {"Content-Type": "application/problem+json"}, "campos": {"errors.length": 1, "errors.0.parameter": "statu"}, "tem": ["errors.0.detail"]})]},
      {"nome": L("Valor fora da lista: 400", "A value off the list: 400"), "dados": {"pedidos": _ped_status},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos?status=pendnte"}, {"status": 400, "campos": {"errors.0.parameter": "status"}})]},
      {"nome": L("Instante com outro fuso compara pelo instante", "An instant in another offset compares by the instant"), "dados": {"pedidos": _ped_status},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos?criado_desde=2026-12-21T20:00:00-03:00"}, {"status": 200, "campos": {"itens.length": 5, "itens.4.id": "ped_4601"}})]},
      {"nome": L("Dois problemas, dois erros, na ordem da URL", "Two problems, two errors, in URL order"), "dados": {"pedidos": _ped_status},
       "passos": [passo({"metodo": "GET", "rota": "/pedidos?criado_desde=ontem&ordem=asc"}, {"status": 400, "campos": {"errors.length": 2, "errors.0.parameter": "criado_desde", "errors.1.parameter": "ordem"}})]}],
     r'''const STATUS = ["recebido", "separado", "entregue"];
const RFC3339 = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})$/;

const REGRAS = {
  status: (v) => (STATUS.includes(v) ? null : "use recebido, separado ou entregue"),
  criado_desde: (v) => (RFC3339.test(v) && !isNaN(Date.parse(v)) ? null : "instante RFC 3339 com fuso"),
};

function tratar(pedido, ctx) {
  const errors = [];
  for (const [parameter, valor] of Object.entries(pedido.consulta)) {
    const regra = REGRAS[parameter];
    const detail = regra ? regra(valor) : "parâmetro desconhecido; aceitos: " + Object.keys(REGRAS).join(", ");
    if (detail) errors.push({ parameter, detail });
  }
  if (errors.length) {
    return { status: 400, cabecalhos: { "Content-Type": "application/problem+json" }, corpo: { title: "Filtro inválido", status: 400, errors } };
  }

  const { status, criado_desde } = pedido.consulta;
  const desde = criado_desde === undefined ? null : Date.parse(criado_desde);
  const itens = ctx.dados.pedidos.filter((p) =>
    (status === undefined || p.status === status) && (desde === null || Date.parse(p.criado_em) >= desde));
  return { status: 200, cabecalhos: { "Content-Type": "application/json" }, corpo: { itens } };
}
''',
     L("É a mesma peneira do corpo, agora na URL: uma **tabela de regras** é a allowlist, e parâmetro sem regra é erro. Os erros se juntam antes de responder. O instante se compara como instante: `2026-12-21T20:00:00-03:00` é 23:00 em UTC, mas como texto ele vem \"antes\" de `22:59:59.900Z`, e a comparação de strings traria um pedido a mais.",
       "It's the same sieve as for the body, now on the URL: a **table of rules** is the allowlist, and a parameter with no rule is an error. Errors are collected before replying. The instant is compared as an instant: `2026-12-21T20:00:00-03:00` is 23:00 UTC, but as text it sorts \"before\" `22:59:59.900Z`, and comparing strings would bring back one order too many."),
     [L("Como o seu código descobre que `statu` não é um parâmetro aceito? E como compara instantes com fusos diferentes?", "How does your code find out that `statu` isn't an accepted parameter? And how does it compare instants in different offsets?"),
      L("Percorra `Object.entries(pedido.consulta)` contra uma tabela `{ status: regra, criado_desde: regra }`; compare `Date.parse(p.criado_em) >= Date.parse(criado_desde)`.", "Walk `Object.entries(pedido.consulta)` against a table `{ status: rule, criado_desde: rule }`; compare `Date.parse(p.criado_em) >= Date.parse(criado_desde)`.")]),
  L("Junte **todos** os erros contra uma **allowlist** antes de responder, e pagine por **posição na ordem total**, com teto e `proximo` só quando sobrar item.", "Collect **every** error against an **allowlist** before replying, and paginate by **position in the total ordering**, with a ceiling and `proximo` only when items are left over."),
  [escolha(L("Qual teste recusa `\"qtd\": 12.5` e `\"qtd\": \"12\"` de uma vez?", "Which check rejects both `\"qtd\": 12.5` and `\"qtd\": \"12\"`?"),
     [(L("typeof qtd === \"number\"", "typeof qtd === \"number\""), False, L("12.5 é number e passa.", "12.5 is a number and gets through.")),
      (L("Number.isInteger(qtd)", "Number.isInteger(qtd)"), True, L("Isso: recusa fração e string.", "Right: it rejects fractions and strings.")),
      (L("parseInt(qtd) > 0", "parseInt(qtd) > 0"), False, L("parseInt aceita os dois e corta 12.5 para 12.", "parseInt accepts both and truncates 12.5 to 12."))],
     L("Inteiro é `Number.isInteger`, sem conversão.", "Integer means `Number.isInteger`, with no conversion."),
     [L("Qual deles converte o valor antes de conferir?", "Which of them converts the value before checking?"), L("String e fração precisam falhar.", "Strings and fractions must both fail.")]),
   escolha(L("Página com `limit=2` e exatamente 2 itens restantes. O que vai em `proximo`?", "A page with `limit=2` and exactly 2 items left. What goes in `proximo`?"),
     [(L("O cursor do último item", "The last item's cursor"), False, L("Prometeria uma página que vem vazia.", "It would promise a page that comes back empty.")),
      (L("null", "null"), True, L("Isso: não sobrou nada depois da página.", "Right: nothing is left after the page.")),
      (L("O cursor do primeiro item", "The first item's cursor"), False, L("Repetiria a página.", "It would repeat the page."))],
     L("Só há próxima página se sobrou item; peça limit + 1 para saber.", "There's only a next page if items are left over; ask for limit + 1 to find out."),
     [L("Sobrou algum item depois desses 2?", "Is any item left after those 2?"), L("Próxima página vazia é promessa falsa.", "An empty next page is a false promise.")])],
  resumo=L("A borda copiava o corpo inteiro e a listagem paginava por offset; agora a peneira e o cursor são código.", "The edge copied the whole body and the listing paged by offset; now the sieve and the cursor are code."),
  oficina=True))
