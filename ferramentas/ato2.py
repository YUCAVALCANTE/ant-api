"""Ato 2 · Construir: mundos 4 (Storage), 5 (Identity) e 6 (Architecture)."""
from conteudo import *

M = []

# ======================= Mundo 4 · Storage =======================
M.append(missao("m04a", 4, L("O estoque que contava errado", "The stock that counted wrong"), "ada",
  L("Terça, 10h14. Dois pedidos de 30 sementes chegaram em POST /pedidos com 20 ms de diferença. O estoque marcava 40. Os dois foram aceitos e o estoque agora diz 10, mas 60 sementes foram prometidas. Na mesma semana, o servidor caiu entre baixar o estoque e gravar o pedido: 12 sementes sumiram da contagem sem pedido nenhum. No painel, a Ruth e o Tico editaram o preço da semente ao mesmo tempo e a mudança da Ruth desapareceu.",
    "Tuesday, 10:14. Two orders for 30 seeds hit POST /pedidos 20 ms apart. Stock showed 40. Both were accepted and stock now reads 10, yet 60 seeds were promised. That same week the server crashed between decrementing stock and saving the order: 12 seeds vanished from the count with no order at all. In the dashboard, Ruth and Tico edited the seed price at the same time and Ruth's change disappeared."),
  L("Uma **transação** agrupa escritas que precisam valer juntas: ou todas são confirmadas (commit) ou nenhuma (rollback). Ela resolve a falha no meio, mas não resolve sozinha a concorrência: dois pedidos que leem 40 e gravam 40 − 30 por cima um do outro causam uma **atualização perdida**. Dentro do servidor, a saída é uma escrita condicional e atômica (\"baixe 30 só se houver 30\"). Quando o cliente edita um recurso, usa-se **concorrência otimista**: o servidor manda um **ETag** com a versão, o cliente devolve no **If-Match** e, se a versão mudou, recebe **412 Precondition Failed** (RFC 9110). Para obrigar o cliente a mandar a pré-condição, o servidor recusa pedidos sem ela com **428 Precondition Required** (RFC 6585).",
    "A **transaction** groups writes that must hold together: either all are committed or none are (rollback). It fixes the crash halfway through, but it doesn't fix concurrency on its own: two requests that both read 40 and write 40 − 30 over each other cause a **lost update**. Inside the server, the answer is a conditional, atomic write (\"take 30 only if there are 30\"). When the client edits a resource, you use **optimistic concurrency**: the server sends an **ETag** carrying the version, the client sends it back in **If-Match**, and if the version has changed it gets **412 Precondition Failed** (RFC 9110). To force clients to send the precondition, the server rejects requests without it with **428 Precondition Required** (RFC 6585)."),
  [termo(L("Transação", "Transaction"), L("Um grupo de escritas que é confirmado inteiro ou desfeito inteiro.", "A group of writes that is committed in full or rolled back in full.")),
   termo(L("Atualização perdida", "Lost update"), L("Duas escritas partem do mesmo valor lido e a segunda apaga o efeito da primeira.", "Two writes start from the same value read and the second wipes out the first one's effect.")),
   termo(L("ETag e If-Match", "ETag and If-Match"), L("A versão do recurso enviada pelo servidor e devolvida pelo cliente como condição para gravar.", "The resource version sent by the server and returned by the client as a condition for writing.")),
   termo(L("412 e 428", "412 and 428"), L("412: a pré-condição enviada não vale mais. 428: o servidor exige uma pré-condição e ela não veio.", "412: the precondition sent no longer holds. 428: the server requires a precondition and none was sent."))],
  [escolha(L("POST /pedidos faz três coisas: baixa o estoque, grava o pedido e manda um e-mail de confirmação. Como organizar isso para a queda de terça não se repetir?", "POST /pedidos does three things: decrements stock, saves the order and sends a confirmation email. How should this be organised so Tuesday's crash doesn't happen again?"),
     [(L("Estoque e pedido numa transação; e-mail só depois do commit", "Stock and order in one transaction; email only after commit"), True,
       L("Isso: as duas escritas valem juntas, e o e-mail só sai quando há algo confirmado para anunciar.", "Right: both writes hold together, and the email only goes out once there is something committed to announce.")),
      (L("Estoque, pedido e e-mail, os três dentro da transação", "Stock, order and email, all three inside the transaction"), False,
       L("O e-mail não volta atrás num rollback: se o commit falhar, o cliente recebeu a confirmação de um pedido que não existe.", "An email can't be undone by a rollback: if the commit fails, the customer got a confirmation for an order that doesn't exist.")),
      (L("Cada escrita na sua transação, estoque primeiro para não vender a mais", "Each write in its own transaction, stock first to avoid overselling"), False,
       L("É exatamente o bug de terça: a queda entre as duas transações deixa o estoque baixado sem pedido.", "That is exactly Tuesday's bug: a crash between the two transactions leaves stock decremented with no order."))],
     L("Escritas no mesmo banco que precisam valer juntas vão numa só transação. Efeitos externos (e-mail, chamada a parceiro) não participam do rollback, então ficam **depois do commit**, de preferência por uma fila.", "Writes to the same database that must hold together go in a single transaction. External effects (email, calls to a partner) don't take part in the rollback, so they go **after the commit**, ideally through a queue."),
     [L("O que acontece com cada passo se o servidor cair no meio?", "What happens to each step if the server crashes halfway?"), L("Um rollback desfaz linhas no banco. Ele consegue desfazer um e-mail enviado?", "A rollback undoes rows in the database. Can it unsend an email?")]),
   numero(L("Estoque 40. O pedido A lê 40, o pedido B lê 40. A grava 40 − 30 = 10. B grava 40 − 30 = 10. Quantas sementes foram prometidas além do que existia?", "Stock is 40. Order A reads 40, order B reads 40. A writes 40 − 30 = 10. B writes 40 − 30 = 10. How many seeds were promised beyond what existed?"),
     20, L("Foram prometidas 30 + 30 = 60 sementes, mas só havia 40: **20** a mais. E o estoque ainda mostra 10, então o próximo cliente também vai comprar o que não existe.", "30 + 30 = 60 seeds were promised, but there were only 40: **20** too many. And stock still shows 10, so the next customer will also buy what doesn't exist."),
     [L("Some o que foi prometido e compare com o que havia.", "Add up what was promised and compare it with what there was."), L("60 prometidas, 40 existentes.", "60 promised, 40 existing.")], unidade=L("sementes", "seeds"), tolerancia=0.1,
     dica_erro=L("Não é o valor que o estoque mostra: é quanto se vendeu além das 40.", "It isn't the value stock shows: it's how much was sold beyond the 40.")),
   escolha(L("O Tico propõe: \"é só pôr a leitura e a gravação do estoque dentro de uma transação\". A colônia roda 3 réplicas do portão. Qual é a forma mais segura de baixar o estoque?", "Tico suggests: \"just put the stock read and write inside a transaction\". The colony runs 3 replicas of the gate. What is the safest way to decrement stock?"),
     [(L("Ler, subtrair no código e gravar, dentro de uma transação", "Read, subtract in code and write, inside a transaction"), False,
       L("No nível de isolamento padrão da maioria dos bancos, duas transações ainda leem 40 ao mesmo tempo. A transação sozinha não impede a atualização perdida.", "At the default isolation level of most databases, two transactions can still both read 40. The transaction alone doesn't prevent the lost update.")),
      (L("Uma trava (mutex) no código do portão em volta da baixa", "A lock (mutex) in the gate's code around the decrement"), False,
       L("A trava vive em um processo; as outras 2 réplicas não a enxergam.", "The lock lives in one process; the other 2 replicas can't see it.")),
      (L("Escrita condicional: baixar 30 só se houver 30", "A conditional write: take 30 only if 30 remain"), True,
       L("Isso: o banco faz a conferência e a baixa num passo só. Se nenhuma linha mudou, o estoque acabou e a resposta é um erro de negócio.", "Yes: the database checks and decrements in one step. If no row changed, stock ran out and the answer is a business error."))],
     L("A conferência e a escrita precisam ser **um passo atômico no banco**, não duas idas do código. Travar no processo não serve com várias réplicas. Aumentar o isolamento também resolve, mas com custo e retentativas; os detalhes de isolamento são assunto do curso de SQL.", "The check and the write must be **one atomic step in the database**, not two round trips from the code. Locking in the process doesn't work with several replicas. Raising the isolation level also works, at a cost and with retries; isolation details belong to the SQL course."),
     [L("Onde mora a única fonte de verdade que as 3 réplicas compartilham?", "Where is the single source of truth all 3 replicas share?"), L("Pense em pedir ao banco \"diminua se ainda houver\" em vez de \"grave este número\".", "Think of asking the database \"decrease it if there's still enough\" instead of \"write this number\".")]),
   escolha(L("A Ruth e o Tico abriram o produto ao mesmo tempo. A Ruth salvou primeiro. O que o servidor deve responder ao PUT do Tico?", "Ruth and Tico opened the product at the same time. Ruth saved first. What should the server answer to Tico's PUT?"),
     [(L("409 Conflict, porque há conflito com o estado atual", "409 Conflict, because it conflicts with the current state"), False,
       L("Para If-Match que falhou, a RFC 9110 define um código próprio. 409 serve para outros conflitos de estado.", "For a failed If-Match, RFC 9110 defines its own code. 409 is for other state conflicts.")),
      (L("412 Precondition Failed, com o ETag atual \"v8\"", "412 Precondition Failed, with the current ETag \"v8\""), True,
       L("Isso: a condição \"só grave se ainda for v7\" é falsa, e o cliente sabe que precisa reler.", "Right: the condition \"only write if it's still v7\" is false, and the client knows it must reread.")),
      (L("200 OK e grava, porque o Tico é o último a salvar", "200 OK and save, because Tico saved last"), False,
       L("É a atualização perdida: o preço da Ruth some sem ninguém saber.", "That's the lost update: Ruth's price disappears and nobody knows.")),],
     L("O If-Match transforma o PUT em \"grave **só se** a versão ainda for v7\". A versão atual é v8, então a pré-condição falha: **412**. O cliente relê, mostra a diferença e decide de novo.", "If-Match turns the PUT into \"write **only if** the version is still v7\". The current version is v8, so the precondition fails: **412**. The client rereads, shows the difference and decides again."),
     [L("O Tico mandou uma condição. Ela ainda é verdadeira?", "Tico sent a condition. Is it still true?"), L("A RFC 9110 tem um código só para pré-condição falha.", "RFC 9110 has a code just for a failed precondition.")],
     contexto=troca(L("Duas abas, um produto", "Two tabs, one product"),
       "GET /produtos/semente          → 200 OK  ETag: \"v7\"   (Ruth)\nGET /produtos/semente          → 200 OK  ETag: \"v7\"   (Tico)\nPUT /produtos/semente  If-Match: \"v7\"  {\"preco\": 32}  → 200 OK  ETag: \"v8\"   (Ruth)\nPUT /produtos/semente  If-Match: \"v7\"  {\"preco\": 28}  → ???          (Tico)")),
   multipla(L("O app do Tico recebeu 412. Quais reações do cliente estão certas?", "Tico's app received a 412. Which client reactions are correct?"),
     [(L("Fazer GET de novo para pegar a versão atual e o novo ETag", "GET again to fetch the current version and the new ETag"), True),
      (L("Mostrar a diferença à pessoa e deixá-la decidir", "Show the person the difference and let them decide"), True),
      (L("Reenviar o mesmo PUT com If-Match: * para forçar", "Resend the same PUT with If-Match: * to force it"), False),
      (L("Repetir o mesmo PUT com backoff até passar", "Retry the same PUT with backoff until it goes through"), False)],
     L("412 não passa sozinho: a versão mudou e vai continuar mudada. O cliente **relê e decide de novo**. If-Match: * só confere se o recurso existe, então forçaria a sobrescrita, reintroduzindo a atualização perdida.", "A 412 won't go away on its own: the version has changed and will stay changed. The client **rereads and decides again**. If-Match: * only checks that the resource exists, so it would force the overwrite and bring back the lost update."),
     [L("Repetir o mesmo pedido muda a versão que está no servidor?", "Does repeating the same request change the version on the server?"), L("If-Match: * casa com qualquer versão existente.", "If-Match: * matches any existing version.")]),
   bancada(L("Ajuste o servidor para que nenhuma edição se perca e nenhuma queda deixe o estoque sem pedido.", "Set up the server so no edit is lost and no crash leaves stock without an order."),
     [("trava", L("Controle de versão no PUT", "Version control on PUT"),
       [("nenhuma", L("nenhum: o último a gravar vence", "none: last writer wins")),
        ("opcional", L("conferir If-Match quando vier", "check If-Match when present")),
        ("obrigatoria", L("exigir If-Match em todo PUT", "require If-Match on every PUT"))]),
      ("conflito", L("Quando o If-Match não bate", "When If-Match doesn't match"),
       [("409", L("responder 409 Conflict", "answer 409 Conflict")), ("412", L("responder 412 Precondition Failed", "answer 412 Precondition Failed"))]),
      ("transacao", L("POST /pedidos", "POST /pedidos"),
       [("separadas", L("baixa e pedido em transações separadas", "decrement and order in separate transactions")),
        ("unica", L("baixa e pedido na mesma transação", "decrement and order in the same transaction"))])],
     {"trava": "nenhuma", "conflito": "409", "transacao": "separadas"},
     [teste(L("Edição concorrente", "Concurrent edit"), "PUT /produtos/semente\nIf-Match: \"v7\"        (versão atual: \"v8\")\n{\"preco\": 28}",
        [caso({"trava": "nenhuma"}, L("200 OK · ETag: \"v9\" · o preço 32 da Ruth foi sobrescrito sem aviso", "200 OK · ETag: \"v9\" · Ruth's price of 32 was overwritten without warning"), False),
         caso({"conflito": "412"}, L("412 Precondition Failed · versão atual \"v8\"; releia antes de gravar", "412 Precondition Failed · current version \"v8\"; reread before writing"), True),
         caso({}, L("409 Conflict · o cliente HTTP do painel não reconhece como pré-condição falha e mostra \"erro desconhecido\"", "409 Conflict · the dashboard's HTTP client doesn't recognise it as a failed precondition and shows \"unknown error\""), False)]),
      teste(L("Cliente antigo sem If-Match", "Old client without If-Match"), "PUT /produtos/semente\n{\"preco\": 25}",
        [caso({"trava": "obrigatoria"}, L("428 Precondition Required · envie If-Match com o ETag de GET /produtos/semente", "428 Precondition Required · send If-Match with the ETag from GET /produtos/semente"), True),
         caso({}, L("200 OK · ETag: \"v9\" · gravou por cima da versão \"v8\" às cegas", "200 OK · ETag: \"v9\" · blindly overwrote version \"v8\""), False)]),
      teste(L("Edição com a versão em dia", "Edit with an up-to-date version"), "PUT /produtos/semente\nIf-Match: \"v8\"\n{\"preco\": 30}",
        [caso({}, "200 OK · ETag: \"v9\"", True)]),
      teste(L("Queda no meio do pedido", "Crash in the middle of an order"), "POST /pedidos\n{\"item\":\"semente\",\"qtd\":12}\n(o jardim de fungo esgota o tempo ao gravar o pedido)",
        [caso({"transacao": "unica"}, L("500 Internal Server Error · rollback: estoque continua 40, nenhum pedido criado", "500 Internal Server Error · rollback: stock still 40, no order created"), True),
         caso({}, L("500 Internal Server Error · estoque 28, nenhum pedido: 12 sementes sumiram", "500 Internal Server Error · stock 28, no order: 12 seeds vanished"), False)])],
     {"trava": "obrigatoria", "conflito": "412", "transacao": "unica"},
     L("Conferir If-Match só quando vem deixa os clientes antigos sobrescreverem às cegas; **exigir** a pré-condição (428 quando falta) fecha essa porta. Quando ela falha, o código certo é **412**, que clientes e bibliotecas HTTP entendem como \"releia\". E as duas escritas do pedido só ficam consistentes **na mesma transação**.", "Checking If-Match only when present lets old clients blindly overwrite; **requiring** the precondition (428 when missing) closes that door. When it fails, the right code is **412**, which HTTP clients and libraries understand as \"reread\". And the order's two writes only stay consistent **in the same transaction**."),
     [L("Rode a bateria e veja qual teste cada campo faz falhar.", "Run the battery and see which test each field makes fail."), L("O cliente antigo não manda If-Match: o que o servidor precisa fazer com quem não manda?", "The old client sends no If-Match: what must the server do with those who don't?")])],
  escolha(L("O framework da colônia gera ETags fracos, como W/\"a1\", porque comprime as respostas. Desde então, todo PUT com If-Match: W/\"a1\" recebe 412, mesmo sem ninguém ter editado. Por quê?", "The colony's framework generates weak ETags, like W/\"a1\", because it compresses responses. Since then, every PUT with If-Match: W/\"a1\" gets a 412, even when nobody has edited. Why?"),
     [(L("If-Match usa comparação forte, e ETag fraco nunca casa nela", "If-Match uses strong comparison, and a weak ETag never matches it"), True,
       L("Isso: para gravar com segurança, a RFC 9110 exige comparação forte. Gere um ETag forte a partir da versão do recurso.", "Right: to write safely, RFC 9110 requires strong comparison. Generate a strong ETag from the resource version.")),
      (L("O cliente deveria tirar o W/ antes de mandar o If-Match", "The client should strip the W/ before sending If-Match"), False,
       L("O servidor continuaria guardando um validador fraco; a comparação forte ainda falharia, e o cliente estaria mentindo sobre a versão.", "The server would still hold a weak validator; strong comparison would still fail, and the client would be lying about the version.")),
      (L("O servidor deveria responder 409 em vez de 412 nesses casos", "The server should answer 409 instead of 412 in these cases"), False,
       L("Trocar o código não muda o fato de que a comparação nunca casa.", "Changing the code doesn't change the fact that the comparison never matches."))],
     L("ETag fraco (W/) diz \"conteúdo equivalente\", bom para cache. If-Match pede **comparação forte**, então um ETag fraco nunca passa. Para concorrência otimista, use um ETag forte derivado da versão do registro, não do corpo comprimido.", "A weak ETag (W/) says \"equivalent content\", fine for caching. If-Match demands **strong comparison**, so a weak ETag never passes. For optimistic concurrency, use a strong ETag derived from the record version, not from the compressed body."),
     [L("A RFC 9110 define dois tipos de comparação de ETag. Qual o If-Match usa?", "RFC 9110 defines two kinds of ETag comparison. Which one does If-Match use?"), L("Na comparação forte, os dois lados precisam ser fortes e iguais.", "In strong comparison, both sides must be strong and equal.")]),
  L("Escritas que andam juntas vão na mesma transação; edição concorrente exige versão (ETag + If-Match).", "Writes that belong together go in one transaction; concurrent edits require a version (ETag + If-Match)."),
  [escolha(L("O cliente mandou PUT sem If-Match numa rota que exige a pré-condição. Qual código?", "The client sent a PUT without If-Match on a route that requires the precondition. Which code?"),
     [(L("412 Precondition Failed", "412 Precondition Failed"), False, L("412 é para pré-condição enviada que falhou; aqui nenhuma foi enviada.", "412 is for a precondition that was sent and failed; here none was sent.")),
      (L("428 Precondition Required", "428 Precondition Required"), True, L("Isso: a RFC 6585 criou o 428 para exigir pedidos condicionais.", "Right: RFC 6585 created 428 to require conditional requests.")),
      (L("400 Bad Request, campo ausente", "400 Bad Request, missing field"), False, L("Genérico demais: o cliente não descobre o que faltou.", "Too generic: the client can't tell what was missing."))],
     L("Faltou a condição: **428**. Condição enviada e falsa: 412.", "Condition missing: **428**. Condition sent and false: 412."),
     [L("A condição veio ou não veio?", "Was the condition sent or not?"), L("Um código é para \"falhou\", o outro para \"faltou\".", "One code is for \"failed\", the other for \"missing\".")])],
  resumo=L("Pedidos concorrentes e quedas no meio deixam o estoque e os preços inconsistentes.", "Concurrent requests and crashes halfway through leave stock and prices inconsistent.")))

M.append(missao("m04b", 4, L("O pedido que chegou duas vezes", "The order that arrived twice"), "tico",
  L("Sexta, 18h02. A Colônia Ipê mandou POST /pedidos com 12 sementes. O portão gravou o pedido #4512 em 2,8 s, mas o cliente da Ipê desistiu depois de 2,5 s e repetiu a chamada. Resultado: #4512 e #4513, 24 sementes separadas e uma cobrança em dobro. O Tico já tem uma ideia: \"é só recusar pedido igual do mesmo cliente nos últimos 5 minutos\".",
    "Friday, 18:02. Colônia Ipê sent POST /pedidos for 12 seeds. The gate saved order #4512 in 2.8 s, but Ipê's client gave up after 2.5 s and retried the call. Result: #4512 and #4513, 24 seeds set aside and a double charge. Tico already has an idea: \"just reject an identical order from the same client within the last 5 minutes\"."),
  L("Uma operação é **idempotente** quando fazê-la várias vezes tem o mesmo efeito que fazê-la uma vez. Pela RFC 9110, GET, HEAD, OPTIONS e TRACE (seguros), PUT e DELETE são idempotentes; POST e PATCH não são. Para tornar um POST seguro de repetir, o cliente gera uma **Idempotency-Key** única por operação (como na API da Stripe) e o servidor guarda a chave, uma impressão do corpo e a resposta. A chave vale dentro do cliente autenticado e da rota: o servidor guarda (cliente, rota, chave), nunca a chave sozinha. Mesma chave e mesmo corpo: devolve a resposta guardada. Mesma chave e corpo diferente: erro explícito. Mesma chave enquanto a primeira ainda processa: **409**, tente depois. A chave tem prazo (a Stripe guarda por pelo menos 24 h), e o prazo precisa cobrir a janela em que o cliente pode reenviar.",
    "An operation is **idempotent** when doing it several times has the same effect as doing it once. Under RFC 9110, GET, HEAD, OPTIONS and TRACE (safe), PUT and DELETE are idempotent; POST and PATCH are not. To make a POST safe to retry, the client generates a unique **Idempotency-Key** per operation (as in Stripe's API) and the server stores the key, a fingerprint of the body and the response. The key is scoped to the authenticated client and the route: the server stores (client, route, key), never the key alone. Same key and same body: return the stored response. Same key and a different body: an explicit error. Same key while the first is still processing: **409**, try later. The key expires (Stripe keeps it for at least 24 h), and that window must cover the time during which the client may resend."),
  [termo(L("Idempotente", "Idempotent"), L("Repetir tem o mesmo efeito que fazer uma vez.", "Repeating has the same effect as doing it once.")),
   termo(L("Idempotency-Key", "Idempotency-Key"), L("Identificador único que o cliente gera para uma operação e repete em cada nova tentativa dela.", "A unique identifier the client generates for one operation and repeats on every retry of it.")),
   termo(L("Impressão do corpo", "Body fingerprint"), L("Um hash do corpo do pedido, guardado com a chave para detectar reuso com outro conteúdo.", "A hash of the request body, stored with the key to detect reuse with different content."))],
  [escolha(L("O que há de errado com a ideia do Tico (recusar pedido igual do mesmo cliente em 5 minutos)?", "What's wrong with Tico's idea (reject an identical order from the same client within 5 minutes)?"),
     [(L("Nada: basta aumentar a janela para 1 hora e cobre tudo", "Nothing: just widen the window to 1 hour and it covers everything"), False,
       L("Uma janela maior bloqueia ainda mais pedidos legítimos e continua sem cobrir quem reenvia depois.", "A wider window blocks even more legitimate orders and still misses whoever resends later.")),
      (L("Bloqueia dois pedidos iguais legítimos e não pega reenvio depois de 5 min", "It blocks two legitimate identical orders and misses a resend after 5 min"), True,
       L("Isso: o servidor está adivinhando a intenção pelo conteúdo. Só o cliente sabe se é a mesma operação ou uma nova.", "Right: the server is guessing intent from content. Only the client knows whether it's the same operation or a new one.")),
      (L("Nada, desde que o banco tenha unicidade em cliente + item + qtd", "Nothing, as long as the database enforces uniqueness on client + item + qty"), False,
       L("Isso proíbe para sempre a Ipê de pedir 12 sementes duas vezes na vida.", "That forbids Ipê from ever ordering 12 seeds twice in its lifetime."))],
     L("Conteúdo igual não quer dizer operação repetida. A Ipê pode querer dois lotes de 12. A identidade da operação tem que vir **do cliente**, numa chave que ele gera uma vez e repete em cada tentativa.", "Identical content doesn't mean a repeated operation. Ipê may want two lots of 12. The operation's identity has to come **from the client**, in a key it generates once and repeats on every attempt."),
     [L("Como o servidor distingue \"a mesma compra de novo\" de \"uma segunda compra igual\"?", "How does the server tell \"the same purchase again\" from \"a second identical purchase\"?"), L("Quem sabe a intenção é quem envia.", "Whoever sends it knows the intent.")]),
   escolha(L("A Ipê repete o POST com a mesma Idempotency-Key e o mesmo corpo, e o pedido #4512 já foi criado. O que o servidor devolve?", "Ipê retries the POST with the same Idempotency-Key and the same body, and order #4512 has already been created. What does the server return?"),
     [(L("409 Conflict: \"esse pedido já existe\"", "409 Conflict: \"this order already exists\""), False,
       L("O cliente trata como falha; a pessoa tenta de novo com chave nova e cria o duplicado que você queria evitar.", "The client treats it as a failure; the person tries again with a new key and creates the duplicate you wanted to avoid.")),
      (L("200 OK sem corpo, só para avisar que já foi", "200 OK with no body, just to say it's done"), False,
       L("O cliente desistiu da primeira resposta; sem o corpo, ele nunca descobre o número #4512.", "The client gave up on the first response; without the body, it never learns the number #4512.")),
      (L("A resposta guardada: 201 com o #4512", "The stored response: 201 with #4512"), True,
       L("Isso: para o cliente, é como se a primeira resposta tivesse finalmente chegado.", "Right: for the client, it's as if the first response had finally arrived."))],
     L("A repetição devolve **a mesma resposta** da primeira vez: mesmo status, mesmo corpo. O cliente não precisa saber se foi a primeira ou a quinta tentativa.", "The retry returns **the same response** as the first time: same status, same body. The client doesn't need to know whether it was the first or the fifth attempt."),
     [L("O que o cliente perdeu quando desistiu aos 2,5 s?", "What did the client lose when it gave up at 2.5 s?"), L("Ele precisa do número do pedido.", "It needs the order number.")]),
   escolha(L("A mesma chave folha-77 chega com {\"qtd\": 40}, mas foi usada antes com {\"qtd\": 12}. O que fazer?", "The same key folha-77 arrives with {\"qtd\": 40}, but was used before with {\"qtd\": 12}. What should happen?"),
     [(L("Devolver a resposta guardada do pedido de 12", "Return the stored response for the order of 12"), False,
       L("O cliente acha que pediu 40 e recebe confirmação de 12, sem nenhum aviso.", "The client thinks it ordered 40 and gets a confirmation for 12, without any warning.")),
      (L("Recusar com 422: corpo diferente", "Reject with 422: different body"), True,
       L("Isso: é bug do cliente, e repetir não resolve; ele precisa gerar uma chave nova para a operação nova.", "Right: it's a client bug and retrying won't fix it; it must generate a new key for the new operation.")),
      (L("Criar um pedido novo de 40, pois o corpo mudou", "Create a new order for 40, since the body changed"), False,
       L("Então a chave não protege nada: um cliente com bug que muda o corpo duplica pedidos.", "Then the key protects nothing: a buggy client that alters the body duplicates orders."))],
     L("O rascunho da IETF para o cabeçalho Idempotency-Key recomenda **422** para chave reusada com outro corpo e **409** para repetição enquanto a primeira ainda processa. Algumas APIs usam 409 para os dois. O que importa é distinguir os casos (pelo código ou pelo type do problem details), porque a ação do cliente muda: corrigir o bug ou esperar e repetir.", "The IETF draft for the Idempotency-Key header recommends **422** for a key reused with a different body and **409** for a retry while the first is still processing. Some APIs use 409 for both. What matters is telling the cases apart (by code or by the problem details type), because the client's action differs: fix the bug, or wait and retry."),
     [L("Isso é uma repetição ou uma operação diferente com a chave errada?", "Is this a retry or a different operation with the wrong key?"), L("Repetir o mesmo pedido nunca vai dar certo: o erro é de quem montou o pedido.", "Repeating the same request will never work: the error belongs to whoever built it.")]),
   classificar(L("O portão recebe estes pedidos com Idempotency-Key. Para cada um, o que o servidor deve fazer?", "The gate receives these requests with an Idempotency-Key. For each one, what should the server do?"),
     [("guardada", L("Devolver a resposta guardada", "Return the stored response")), ("nova", L("Tratar como operação nova", "Treat as a new operation")), ("422", L("Recusar com 422", "Reject with 422"))],
     [(L("Ipê, POST /pedidos, folha-77, mesmo corpo, 40 s depois", "Ipê, POST /pedidos, folha-77, same body, 40 s later"), "guardada"),
      (L("Serra, POST /pedidos, folha-77, corpo igual ao da Ipê", "Serra, POST /pedidos, folha-77, same body as Ipê's"), "nova"),
      (L("Ipê, POST /reembolsos, folha-77", "Ipê, POST /reembolsos, folha-77"), "nova"),
      (L("Ipê, POST /pedidos, folha-77, mas com qtd 40", "Ipê, POST /pedidos, folha-77, but with qtd 40"), "422"),
      (L("Token da Serra reenvia folha-77, copiada de um log da Ipê", "A Serra token resends folha-77, copied from an Ipê log"), "nova")],
     L("A identidade da operação é **(cliente autenticado, rota, chave)**, nunca a chave sozinha. Duas colônias podem gerar `folha-77` por acaso, e quem copia a chave de outro cliente não pode receber a resposta guardada dele: isso entregaria o pedido alheio. O rascunho da IETF para o Idempotency-Key sugere compor a chave com dados que só o servidor conhece, como o cliente do token. Dentro do mesmo cliente e da mesma rota, mesmo corpo é repetição e corpo diferente é erro.", "The operation's identity is **(authenticated client, route, key)**, never the key alone. Two colonies may generate `folha-77` by chance, and whoever copies another client's key mustn't receive that client's stored response: it would hand over someone else's order. The IETF draft for Idempotency-Key suggests combining the key with data only the server knows, such as the token's client. Within the same client and route, the same body is a retry and a different body is an error."),
     [L("De quem é a chave: do mundo inteiro ou de quem a gerou?", "Whose key is it: the whole world's, or whoever generated it?"), L("Compare cliente, rota e corpo, nessa ordem.", "Compare client, route and body, in that order.")]),
   numero(L("No pico, o portão recebe 1.200 pedidos por minuto, cada um com chave própria, e guarda cada chave por 24 h. Quantos registros de chave ficam guardados ao mesmo tempo, no regime estável?", "At peak, the gate receives 1,200 orders per minute, each with its own key, and keeps each key for 24 h. How many key records are stored at once, in steady state?"),
     1728000, L("1.200 × 60 × 24 = **1.728.000** chaves. Com a resposta guardada (digamos 2 KB), são uns 3,5 GB: o prazo e o tamanho da resposta guardada viram custo real de armazenamento.", "1,200 × 60 × 24 = **1,728,000** keys. With the stored response (say 2 KB), that's about 3.5 GB: the retention window and stored response size become a real storage cost."),
     [L("Quantos pedidos chegam em 24 horas?", "How many orders arrive in 24 hours?"), L("Por minuto × minutos por hora × horas.", "Per minute × minutes per hour × hours.")], unidade=L("chaves", "keys"), tolerancia=1,
     dica_erro=L("Confira: 1.200 por minuto, 60 minutos, 24 horas.", "Check: 1,200 per minute, 60 minutes, 24 hours.")),
   bancada(L("Ajuste o portão para que nenhuma repetição crie pedido duplicado, inclusive com 3 réplicas e várias colônias usando chaves parecidas.", "Set up the gate so no retry creates a duplicate order, even with 3 replicas and several colonies using similar keys."),
     [("chave", L("Idempotency-Key", "Idempotency-Key"),
       [("ignorar", L("ignorar", "ignore")), ("10min", L("guardar chave e resposta por 10 min", "store key and response for 10 min")), ("24h", L("guardar chave e resposta por 24 h", "store key and response for 24 h"))]),
      ("onde", L("Onde guardar", "Where to store"),
       [("memoria", L("na memória da réplica", "in the replica's memory")), ("banco", L("no banco, na transação do pedido, pela chave", "in the database, in the order's transaction, by key")), ("escopo", L("no banco, na transação do pedido, por (cliente, rota, chave)", "in the database, in the order's transaction, by (client, route, key)"))]),
      ("corpo", L("Mesma chave, corpo diferente", "Same key, different body"),
       [("devolver", L("devolver a resposta guardada", "return the stored response")), ("422", L("recusar com 422", "reject with 422"))]),
      ("andamento", L("Mesma chave, primeira ainda processando", "Same key, first still processing"),
       [("processar", L("processar também", "process it too")), ("409", L("travar a chave sem espera e responder 409", "lock the key without waiting and answer 409"))])],
     {"chave": "ignorar", "onde": "memoria", "corpo": "devolver", "andamento": "processar"},
     [teste(L("Repetição após o timeout (cai em outra réplica)", "Retry after timeout (lands on another replica)"), "POST /pedidos\nIdempotency-Key: folha-77\n{\"item\":\"semente\",\"qtd\":12}",
        [caso({"chave": ["10min", "24h"], "onde": ["banco", "escopo"]}, L("201 Created · pedido #4512 (resposta guardada)", "201 Created · order #4512 (stored response)"), True),
         caso({"chave": ["10min", "24h"]}, L("201 Created · pedido #4513  ← duplicado: a réplica 2 não conhecia a chave", "201 Created · order #4513  ← duplicate: replica 2 didn't know the key"), False),
         caso({}, L("201 Created · pedido #4513  ← duplicado", "201 Created · order #4513  ← duplicate"), False)]),
      teste(L("Mesma chave, outro corpo", "Same key, other body"), "POST /pedidos\nIdempotency-Key: folha-77\n{\"item\":\"semente\",\"qtd\":40}",
        [caso({"chave": ["10min", "24h"], "onde": ["banco", "escopo"], "corpo": "422"}, L("422 Unprocessable Content · chave já usada com outro corpo; gere uma chave nova", "422 Unprocessable Content · key already used with another body; generate a new key"), True),
         caso({"chave": ["10min", "24h"], "onde": ["banco", "escopo"]}, L("201 Created · pedido #4512 (12 sementes, e o cliente acha que pediu 40)", "201 Created · order #4512 (12 seeds, and the client thinks it ordered 40)"), False),
         caso({}, L("201 Created · pedido #4514 de 40 sementes", "201 Created · order #4514 for 40 seeds"), False)]),
      teste(L("Repetição concorrente (300 ms depois, a primeira ainda gravando)", "Concurrent retry (300 ms later, the first still writing)"), "POST /pedidos\nIdempotency-Key: folha-91\n{\"item\":\"folha\",\"qtd\":5}",
        [caso({"chave": ["10min", "24h"], "onde": ["banco", "escopo"], "andamento": "409"}, L("409 Conflict · pedido com esta chave ainda em processamento · Retry-After: 1", "409 Conflict · a request with this key is still processing · Retry-After: 1"), True),
         caso({}, L("201 Created · pedido #4515 e #4516  ← as duas tentativas gravaram", "201 Created · orders #4515 and #4516  ← both attempts were saved"), False)]),
      teste(L("App da estação reenvia ao voltar o sinal (6 h depois)", "Station app resends when signal returns (6 h later)"), "POST /pedidos\nIdempotency-Key: folha-63\n{\"item\":\"semente\",\"qtd\":8}",
        [caso({"chave": "24h", "onde": ["banco", "escopo"]}, L("201 Created · pedido #4498 (resposta guardada)", "201 Created · order #4498 (stored response)"), True),
         caso({}, L("201 Created · pedido #4517  ← duplicado: a chave já tinha expirado ou nunca foi guardada", "201 Created · order #4517  ← duplicate: the key had expired or was never stored"), False)]),
      teste(L("Colônia Serra usa a mesma chave folha-77", "Colônia Serra uses the same key folha-77"), "POST /pedidos\nAuthorization: Bearer ...(colonia: serra)\nIdempotency-Key: folha-77\n{\"item\":\"folha\",\"qtd\":3}",
        [caso({"chave": ["10min", "24h"], "onde": "escopo"}, L("201 Created · pedido #4518 da Serra (a chave da Serra não colide com a da Ipê)", "201 Created · order #4518 for Serra (Serra's key doesn't clash with Ipê's)"), True),
         caso({"chave": ["10min", "24h"], "onde": "banco", "corpo": "422"}, L("422 Unprocessable Content · \"chave já usada com outro corpo\" · a Serra nunca usou essa chave e não consegue fazer o pedido", "422 Unprocessable Content · \"key already used with another body\" · Serra never used that key and can't place its order"), False),
         caso({"chave": ["10min", "24h"], "onde": "banco"}, L("201 Created · resposta guardada do pedido #4512 da Ipê · a Serra recebe itens e endereço de outra colônia", "201 Created · Ipê's stored response for order #4512 · Serra receives another colony's items and address"), False),
         caso({"chave": ["10min", "24h"]}, L("201 Created · na réplica que atendeu a Ipê, a Serra recebe a resposta do #4512; nas outras, cria o #4518", "201 Created · on the replica that served Ipê, Serra gets the #4512 response; on the others, it creates #4518"), False),
         caso({}, L("201 Created · pedido #4518 da Serra (sem chave guardada não há colisão, mas também não há proteção)", "201 Created · order #4518 for Serra (with no stored key there's no clash, but no protection either)"), True)])],
     {"chave": "24h", "onde": "escopo", "corpo": "422", "andamento": "409"},
     L("Guardar a chave **no banco, na mesma transação do pedido**, faz todas as réplicas enxergarem a mesma verdade e impede que exista pedido sem chave (ou chave sem pedido). O prazo precisa cobrir a janela real de reenvio: o app offline reenvia horas depois, então 10 min não basta. Corpo diferente é erro do cliente (422) e repetição em andamento é \"espere\" (409), dois sinais diferentes. A chave vale por cliente e por rota: guardada sozinha, a Serra colide com a Ipê e pode até receber a resposta guardada de outra colônia. A unicidade da chave no banco serializa as tentativas; para responder 409 em vez de esperar, use uma trava sem espera. (O Retry-After no 409 é convenção da API, não semântica padrão; documente.)", "Storing the key **in the database, in the order's transaction**, makes every replica see the same truth and rules out an order without a key (or a key without an order). The window must cover the real resend window: the offline app resends hours later, so 10 min isn't enough. A different body is a client error (422) and an in-flight retry means \"wait\" (409), two different signals. The key is scoped per client and per route: stored alone, Serra clashes with Ipê and may even receive another colony's stored response. The key's uniqueness constraint serialises attempts; to answer 409 instead of waiting, use a no-wait lock. (Retry-After on a 409 is an API convention, not standard semantics; document it.)"),
     [L("Rode e leia cada falha: qual configuração deixou o duplicado passar?", "Run it and read each failure: which setting let the duplicate through?"), L("Com 3 réplicas, a memória de uma não é vista pelas outras. E quanto tempo o app offline leva para reenviar?", "With 3 replicas, one's memory isn't seen by the others. And how long does the offline app take to resend?")]),
   escolha(L("O processo morreu logo depois do commit do pedido #4512 e antes de mandar a resposta. A Ipê repete com a mesma chave. Qual desenho garante que ela receba o #4512?", "The process died right after committing order #4512 and before sending the response. Ipê retries with the same key. Which design guarantees it receives #4512?"),
     [(L("Gravar a chave num cache depois de responder ao cliente", "Write the key to a cache after responding to the client"), False,
       L("O processo morreu antes de responder, então a chave nunca foi para o cache: a repetição cria #4513.", "The process died before responding, so the key never reached the cache: the retry creates #4513.")),
      (L("Chave, impressão e resposta gravadas na transação do pedido", "Key, fingerprint and response saved in the order's transaction"), True,
       L("Isso: ou o pedido e a chave existem juntos, ou nenhum dos dois. A repetição encontra a resposta guardada.", "Right: either the order and the key exist together, or neither does. The retry finds the stored response.")),
      (L("Marcar a chave \"em andamento\" num commit e \"concluída\" noutro, sem prazo de recuperação", "Mark the key \"in progress\" in one commit and \"done\" in another, with no recovery timeout"), False,
       L("Se cair entre o pedido e o \"concluída\", a chave fica presa em andamento e toda repetição recebe 409 para sempre. Com prazo de recuperação, como os recovery points da Stripe, esse desenho funciona.", "If it crashes between the order and \"done\", the key is stuck in progress and every retry gets 409 forever. With a recovery timeout, like Stripe's recovery points, this design works."))],
     L("A chave só protege se for **atômica com o efeito**: gravada na mesma transação do pedido. Quem marca estado da chave em commits separados precisa de um prazo de recuperação para chaves presas \"em andamento\"; quem grava depois de responder perde a chave numa queda.", "The key only protects you if it is **atomic with the effect**: saved in the same transaction as the order. If you track key state in separate commits, you need a recovery timeout for keys stuck \"in progress\"; if you save it after responding, you lose the key in a crash."),
     [L("Em qual momento exato o processo morreu, e o que já estava gravado?", "At exactly what moment did the process die, and what had already been saved?"), L("Pense no que precisa existir junto: o pedido e o registro da chave.", "Think about what must exist together: the order and the key record.")])],
  escolha(L("POST /transferencias move 50 folhas da câmara de estoque para a de tarefas. A primeira tentativa falhou no meio da gravação (rollback, resposta 500). O cliente repete com a mesma chave e, ao mesmo tempo, o proxy da Ipê também reenvia. O que mantém o saldo consistente?", "POST /transferencias moves 50 leaves from the stock chamber to the tasks chamber. The first attempt failed while writing (rollback, 500 response). The client retries with the same key and, at the same time, Ipê's proxy also resends. What keeps the balance consistent?"),
     [(L("Processar as duas em paralelo: a checagem de saldo barra o excesso", "Process both in parallel: the balance check stops any excess"), False,
       L("Se houver saldo para 100, as duas passam e 100 folhas saem em vez de 50.", "If there's balance for 100, both go through and 100 leaves move instead of 50.")),
      (L("Como o rollback não gravou a chave, uma processa; a outra recebe 409", "Since the rollback didn't save the key, one processes; the other gets 409"), True,
       L("Isso: nada da primeira ficou gravado, nem a chave. A primeira repetição reserva a chave; a concorrente recebe 409 e tenta depois, quando já encontra a resposta.", "Right: nothing from the first attempt was saved, not even the key. The first retry claims the key; the concurrent one gets 409 and retries later, when it finds the stored response.")),
      (L("Guardar o 500 com a chave e recusar a operação para sempre", "Store the 500 with the key and refuse the operation for good"), False,
       L("Funciona quando não se sabe se houve efeito (a Stripe v1 guarda até o 500 por isso). Aqui o rollback garante que nada foi gravado, então bloquear a chave só obriga o cliente a inventar outra e perde a proteção contra a repetição concorrente.", "That's right when you can't tell whether there was an effect (Stripe v1 stores even the 500 for that reason). Here the rollback guarantees nothing was saved, so locking the key only forces the client to invent another and loses protection against the concurrent retry."))],
     L("Com a chave na mesma transação do efeito, um rollback apaga as duas coisas: a operação pode ser tentada de novo com segurança. Uma trava da chave sem espera garante que **só uma** tentativa concorrente execute; as outras recebem 409 e, depois, a resposta guardada. (Só com a unicidade no banco, a segunda espera o commit da primeira e falha na restrição.)", "With the key in the same transaction as the effect, a rollback erases both: the operation can safely be tried again. A no-wait lock on the key ensures **only one** concurrent attempt runs; the others get 409 and, later, the stored response. (With only the database's uniqueness constraint, the second waits for the first to commit and then fails on the constraint.)"),
     [L("Depois do rollback, o que ficou gravado da primeira tentativa?", "After the rollback, what was left saved from the first attempt?"), L("Duas tentativas simultâneas com a mesma chave: quantas devem executar?", "Two simultaneous attempts with the same key: how many should run?")]),
  L("POST só é seguro de repetir com chave de idempotência: mesma chave e corpo devolvem a mesma resposta; corpo diferente ou repetição em andamento é erro explícito.", "POST is only safe to retry with an idempotency key: same key and body return the same response; a different body or an in-flight retry is an explicit error."),
  [escolha(L("Por que POST não é idempotente pela RFC 9110?", "Why isn't POST idempotent under RFC 9110?"),
     [(L("Porque a semântica do POST permite um efeito novo a cada chamada", "Because POST's semantics allow a new effect on every call"), True, L("Isso: cada POST pode criar ou disparar algo de novo.", "Right: each POST may create or trigger something anew.")),
      (L("Porque POST tem corpo e GET não tem", "Because POST has a body and GET doesn't"), False, L("PUT também tem corpo e é idempotente.", "PUT has a body too and is idempotent.")),
      (L("Porque POST nunca pode ser repetido pelo cliente", "Because the client may never retry a POST"), False, L("Pode, com uma Idempotency-Key.", "It can, with an Idempotency-Key."))],
     L("Idempotência é sobre o efeito. POST não promete efeito único; a chave de idempotência acrescenta essa promessa.", "Idempotency is about the effect. POST doesn't promise a single effect; the idempotency key adds that promise."),
     [L("PUT tem corpo e é idempotente.", "PUT has a body and is idempotent."), L("O que acontece no servidor a cada POST?", "What happens on the server on each POST?")]),
   escolha(L("O app reenvia pedidos pendentes por até 48 h. Qual prazo de chave faz sentido?", "The app resends pending orders for up to 48 h. Which key window makes sense?"),
     [(L("10 minutos, para gastar pouco espaço", "10 minutes, to use little storage"), False, L("Reenvios depois de 10 min viram duplicados.", "Resends after 10 min become duplicates.")),
      (L("24 horas, como a Stripe", "24 hours, like Stripe"), False, L("Copiar o número não cobre a janela de 48 h deste app.", "Copying the number doesn't cover this app's 48 h window.")),
      (L("Pelo menos 48 h, com folga", "At least 48 h, with some margin"), True, L("Isso: o prazo segue a janela real de reenvio.", "Right: the window follows the real resend window."))],
     L("O prazo da chave tem que ser **maior que a janela de reenvio** do cliente.", "The key window must be **longer than the client's resend window**."),
     [L("Até quando o cliente pode repetir?", "Until when can the client retry?"), L("A chave precisa estar viva nesse momento.", "The key must still be alive at that moment.")])],
  resumo=L("O cliente repete um POST depois do timeout e o portão cria pedidos duplicados.", "The client retries a POST after a timeout and the gate creates duplicate orders.")))

# ---------- Oficina do mundo 4 (a pessoa escreve o código) ----------
def _req(metodo, rota, cab=None, corpo=None):
    d = {"metodo": metodo, "rota": rota}
    if cab: d["cabecalhos"] = cab
    if corpo is not None: d["corpo"] = corpo
    return d

_C12 = {"item": "semente", "qtd": 12}
_C40 = {"item": "semente", "qtd": 40}
def _ipe(chave=None, colonia="ipe"):
    h = {"x-colonia": colonia}
    if chave: h["Idempotency-Key"] = chave
    return h

_M04C_INI1 = r'''// POST /pedidos
// O portão já conferiu o token e pôs a colônia do cliente em x-colonia (o cliente não consegue mandar esse cabeçalho).
function tratar(pedido, ctx) {
  if (pedido.metodo !== "POST" || pedido.caminho !== "/pedidos") {
    return { status: 404, corpo: { erro: "rota desconhecida" } };
  }
  // TODO 1: sem Idempotency-Key → 400
  // TODO 2: a chave vale dentro de (colônia, método, rota): monte esse identificador
  // TODO 3: chave já vista → devolva a resposta guardada, sem criar nada

  ctx.dados.pedidos ??= [];
  const novo = { id: ctx.novoId("ped"), item: pedido.corpo.item, qtd: pedido.corpo.qtd };
  ctx.dados.pedidos.push(novo);
  return { status: 201, cabecalhos: { Location: `/pedidos/${novo.id}` }, corpo: novo };
  // TODO 4: guarde a resposta em ctx.dados antes de devolver
}
'''

_M04C_SOL1 = r'''function tratar(pedido, ctx) {
  if (pedido.metodo !== "POST" || pedido.caminho !== "/pedidos") {
    return { status: 404, corpo: { erro: "rota desconhecida" } };
  }
  const chave = pedido.cabecalhos["idempotency-key"];
  if (!chave) {
    return { status: 400, cabecalhos: { "Content-Type": "application/problem+json" },
             corpo: { type: "/erros/sem-chave", title: "Envie o cabeçalho Idempotency-Key", status: 400 } };
  }
  const id = `${pedido.cabecalhos["x-colonia"]} ${pedido.metodo} ${pedido.caminho} ${chave}`;
  const chaves = (ctx.dados.chaves ??= {});
  if (chaves[id]) return chaves[id];

  ctx.dados.pedidos ??= [];
  const novo = { id: ctx.novoId("ped"), item: pedido.corpo.item, qtd: pedido.corpo.qtd };
  ctx.dados.pedidos.push(novo);
  const resposta = { status: 201, cabecalhos: { Location: `/pedidos/${novo.id}` }, corpo: novo };
  chaves[id] = resposta;
  return resposta;
}
'''

_M04C_T1 = [
  {"nome": L("Sem chave: 400 e nenhum pedido criado", "No key: 400 and no order created"), "passos": [
    passo(_req("POST", "/pedidos", _ipe(), _C12), {"status": 400}),
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}, "dados": {"pedidos.length": 1}})]},
  {"nome": L("A repetição devolve a mesma resposta", "The retry returns the same response"), "passos": [
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}, "cabecalhos": {"Location": "/pedidos/ped_1"}}),
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}, "cabecalhos": {"Location": "/pedidos/ped_1"}, "dados": {"pedidos.length": 1}})]},
  {"nome": L("A mesma chave em outra colônia é outro pedido", "The same key from another colony is another order"), "passos": [
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}}),
    passo(_req("POST", "/pedidos", _ipe("folha-77", "sul"), _C12), {"status": 201, "campos": {"id": "ped_2"}}),
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}, "dados": {"pedidos.length": 2}})]},
  {"nome": L("Chave nova é compra nova, mesmo com corpo igual", "A new key is a new purchase, even with the same body"), "passos": [
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}}),
    passo(_req("POST", "/pedidos", _ipe("folha-78"), _C12), {"status": 201, "campos": {"id": "ped_2"}, "dados": {"pedidos.length": 2}})]},
]

_M04C_INI2 = r'''// Registro de cada chave em ctx.dados.chaves[chaveDe(pedido)]:
// { estado: "processando" | "concluido", impressao: corpoCru, criadoEm: ms, resposta }
// Outras réplicas do portão gravam no mesmo lugar, no mesmo formato.
function tratar(pedido, ctx) {
  if (pedido.metodo !== "POST" || pedido.caminho !== "/pedidos") {
    return { status: 404, corpo: { erro: "rota desconhecida" } };
  }
  if (!pedido.cabecalhos["idempotency-key"]) return problema(400, "sem-chave", "Envie o cabeçalho Idempotency-Key");
  const chaves = (ctx.dados.chaves ??= {});
  const reg = chaves[chaveDe(pedido)];
  // TODO: a chave vale 24 h; mesma chave com outro corpo → 422; primeira tentativa ainda processando → 409
  if (reg) return reg.resposta;

  chaves[chaveDe(pedido)] = { estado: "processando", impressao: pedido.corpoCru, criadoEm: ctx.agora() };
  ctx.dados.pedidos ??= [];
  const novo = { id: ctx.novoId("ped"), item: pedido.corpo.item, qtd: pedido.corpo.qtd };
  ctx.dados.pedidos.push(novo);
  const resposta = { status: 201, cabecalhos: { Location: `/pedidos/${novo.id}` }, corpo: novo };
  chaves[chaveDe(pedido)].estado = "concluido";
  chaves[chaveDe(pedido)].resposta = resposta;
  return resposta;
}

function chaveDe(pedido) {
  return `${pedido.cabecalhos["x-colonia"]} ${pedido.metodo} ${pedido.caminho} ${pedido.cabecalhos["idempotency-key"]}`;
}

function problema(status, tipo, titulo) {
  return { status, cabecalhos: { "Content-Type": "application/problem+json" },
           corpo: { type: `/erros/${tipo}`, title: titulo, status } };
}
'''

_M04C_SOL2 = r'''const VALIDADE_MS = 24 * 60 * 60 * 1000;

function tratar(pedido, ctx) {
  if (pedido.metodo !== "POST" || pedido.caminho !== "/pedidos") {
    return { status: 404, corpo: { erro: "rota desconhecida" } };
  }
  if (!pedido.cabecalhos["idempotency-key"]) return problema(400, "sem-chave", "Envie o cabeçalho Idempotency-Key");
  const chaves = (ctx.dados.chaves ??= {});
  const id = chaveDe(pedido);
  const reg = chaves[id];
  if (reg && ctx.agora() - reg.criadoEm < VALIDADE_MS) {
    if (reg.impressao !== pedido.corpoCru) return problema(422, "chave-reusada", "Esta chave já foi usada com outro corpo");
    if (reg.estado === "processando") return problema(409, "em-andamento", "A primeira tentativa ainda está em andamento");
    return reg.resposta;
  }
  // chave nova ou vencida: ocupa a chave antes de criar, para outra réplica ver
  chaves[id] = { estado: "processando", impressao: pedido.corpoCru, criadoEm: ctx.agora() };
  ctx.dados.pedidos ??= [];
  const novo = { id: ctx.novoId("ped"), item: pedido.corpo.item, qtd: pedido.corpo.qtd };
  ctx.dados.pedidos.push(novo);
  const resposta = { status: 201, cabecalhos: { Location: `/pedidos/${novo.id}` }, corpo: novo };
  chaves[id] = { ...chaves[id], estado: "concluido", resposta };
  return resposta;
}

function chaveDe(pedido) {
  return `${pedido.cabecalhos["x-colonia"]} ${pedido.metodo} ${pedido.caminho} ${pedido.cabecalhos["idempotency-key"]}`;
}

function problema(status, tipo, titulo) {
  return { status, cabecalhos: { "Content-Type": "application/problem+json" },
           corpo: { type: `/erros/${tipo}`, title: titulo, status } };
}
'''

_M04C_T2 = [
  {"nome": L("Mesma chave, outro corpo: 422 e nada novo", "Same key, different body: 422 and nothing new"), "passos": [
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}}),
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C40), {"status": 422, "dados": {"pedidos.length": 1}})]},
  {"nome": L("Outra réplica ainda processa a chave: 409", "Another replica is still processing the key: 409"),
   "dados": {"pedidos": [], "chaves": {"ipe POST /pedidos folha-90": {"estado": "processando", "impressao": "{\"item\":\"semente\",\"qtd\":12}", "criadoEm": 1797850800000 - 2000}}},
   "passos": [passo(_req("POST", "/pedidos", _ipe("folha-90"), _C12), {"status": 409, "dados": {"pedidos.length": 0}})]},
  {"nome": L("A repetição honesta continua devolvendo o guardado", "An honest retry still returns the stored response"), "passos": [
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}}),
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}, "cabecalhos": {"Location": "/pedidos/ped_1"}, "dados": {"pedidos.length": 1}})]},
  {"nome": L("A chave vale 24 h, e não mais", "The key lasts 24 h, and no longer"), "passos": [
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}}),
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}, "dados": {"pedidos.length": 1}}, avancar=86399),
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_2"}, "dados": {"pedidos.length": 2}}, avancar=2)]},
  {"nome": L("Vencida, a chave aceita outro corpo", "Once expired, the key accepts another body"), "passos": [
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C12), {"status": 201, "campos": {"id": "ped_1"}}),
    passo(_req("POST", "/pedidos", _ipe("folha-77"), _C40), {"status": 201, "campos": {"id": "ped_2", "qtd": 40}}, avancar=90000)]},
]

_M04C_INI3 = r'''// GET e PUT /produtos/{nome}. Cada produto em ctx.dados.produtos tem { preco, versao }.
function tratar(pedido, ctx) {
  const m = pedido.caminho.match(/^\/produtos\/([a-z-]+)$/);
  const produto = m && ctx.dados.produtos[m[1]];
  if (!produto) return { status: 404, corpo: { erro: "produto não encontrado" } };

  if (pedido.metodo === "GET") {
    return { status: 200, corpo: { preco: produto.preco } }; // TODO: mande a versão no ETag
  }
  if (pedido.metodo === "PUT") {
    // TODO: sem If-Match → 428; nenhuma ETag do If-Match bate (comparação forte) → 412 com o ETag atual
    produto.preco = pedido.corpo.preco;
    return { status: 200, corpo: { preco: produto.preco } }; // TODO: suba a versão e mande o ETag novo
  }
  return { status: 405, cabecalhos: { Allow: "GET, PUT" } };
}
'''

_M04C_SOL3 = r'''function tratar(pedido, ctx) {
  const m = pedido.caminho.match(/^\/produtos\/([a-z-]+)$/);
  const produto = m && ctx.dados.produtos[m[1]];
  if (!produto) return { status: 404, corpo: { erro: "produto não encontrado" } };
  const etag = `"v${produto.versao}"`;

  if (pedido.metodo === "GET") {
    return { status: 200, cabecalhos: { ETag: etag }, corpo: { preco: produto.preco } };
  }
  if (pedido.metodo === "PUT") {
    const ifMatch = pedido.cabecalhos["if-match"];
    if (ifMatch === undefined) {
      return { status: 428, corpo: { erro: "envie If-Match com o ETag de GET /produtos/" + m[1] } };
    }
    // comparação forte: W/"v8" nunca casa; o cliente pode mandar uma lista
    const aceitas = ifMatch.split(",").map((s) => s.trim());
    if (!aceitas.includes(etag)) {
      return { status: 412, cabecalhos: { ETag: etag }, corpo: { erro: "a versão mudou; releia antes de gravar" } };
    }
    produto.preco = pedido.corpo.preco;
    produto.versao += 1;
    return { status: 200, cabecalhos: { ETag: `"v${produto.versao}"` }, corpo: { preco: produto.preco } };
  }
  return { status: 405, cabecalhos: { Allow: "GET, PUT" } };
}
'''

_PROD = {"produtos": {"semente": {"preco": 32, "versao": 8}}}
def _put(if_match, preco):
    return _req("PUT", "/produtos/semente", {"If-Match": if_match} if if_match else None, {"preco": preco})

_M04C_T3 = [
  {"nome": L("GET entrega a versão no ETag", "GET delivers the version in the ETag"), "dados": _PROD, "passos": [
    passo(_req("GET", "/produtos/semente"), {"status": 200, "cabecalhos": {"ETag": "\"v8\""}, "campos": {"preco": 32}})]},
  {"nome": L("PUT sem If-Match: 428 e nada muda", "PUT without If-Match: 428 and nothing changes"), "dados": _PROD, "passos": [
    passo(_put(None, 25), {"status": 428, "dados": {"produtos.semente.preco": 32}})]},
  {"nome": L("Versão velha: 412 com o ETag atual", "Stale version: 412 with the current ETag"), "dados": _PROD, "passos": [
    passo(_put("\"v7\"", 28), {"status": 412, "cabecalhos": {"ETag": "\"v8\""}, "dados": {"produtos.semente.preco": 32}})]},
  {"nome": L("Ruth grava; a aba antiga do Tico leva 412", "Ruth saves; Tico's old tab gets a 412"), "dados": _PROD, "passos": [
    passo(_put("\"v8\"", 30), {"status": 200, "cabecalhos": {"ETag": "\"v9\""}, "dados": {"produtos.semente.preco": 30, "produtos.semente.versao": 9}}),
    passo(_req("GET", "/produtos/semente"), {"status": 200, "cabecalhos": {"ETag": "\"v9\""}, "campos": {"preco": 30}}),
    passo(_put("\"v8\"", 28), {"status": 412, "dados": {"produtos.semente.preco": 30}})]},
  {"nome": L("ETag fraco não serve para gravar", "A weak ETag can't be used to write"), "dados": _PROD, "passos": [
    passo(_put("W/\"v8\"", 28), {"status": 412, "dados": {"produtos.semente.preco": 32}})]},
  {"nome": L("If-Match com uma lista de ETags", "If-Match with a list of ETags"), "dados": _PROD, "passos": [
    passo(_put("\"v7\", \"v8\"", 27), {"status": 200, "cabecalhos": {"ETag": "\"v9\""}, "dados": {"produtos.semente.preco": 27}})]},
]

_M04C_INI4 = r'''// POST /reservas reserva sementes do estoque (ctx.dados.estoque = { semente: 10, ... }).
// POST /reposicoes já está pronta e não usa chave.
function tratar(pedido, ctx) {
  const d = ctx.dados;
  if (pedido.metodo === "POST" && pedido.caminho === "/reposicoes") {
    const { item, qtd } = pedido.corpo;
    d.estoque[item] = (d.estoque[item] ?? 0) + qtd;
    return { status: 200, corpo: { item, estoque: d.estoque[item] } };
  }
  if (pedido.metodo !== "POST" || pedido.caminho !== "/reservas") {
    return { status: 404, corpo: { erro: "rota desconhecida" } };
  }
  const { item, qtd } = pedido.corpo;
  // TODO: Idempotency-Key, formato de qtd, estoque insuficiente e o que guardar com a chave
  d.estoque[item] -= qtd;
  const reserva = { id: ctx.novoId("res"), item, qtd };
  return { status: 201, corpo: reserva };
}
'''

_M04C_SOL4 = r'''function tratar(pedido, ctx) {
  const d = ctx.dados;
  if (pedido.metodo === "POST" && pedido.caminho === "/reposicoes") {
    const { item, qtd } = pedido.corpo;
    d.estoque[item] = (d.estoque[item] ?? 0) + qtd;
    return { status: 200, corpo: { item, estoque: d.estoque[item] } };
  }
  if (pedido.metodo !== "POST" || pedido.caminho !== "/reservas") {
    return { status: 404, corpo: { erro: "rota desconhecida" } };
  }
  const chave = pedido.cabecalhos["idempotency-key"];
  if (!chave) return problema(400, "sem-chave", "Envie o cabeçalho Idempotency-Key");
  const { item, qtd } = pedido.corpo ?? {};
  // erro de formato: nada começou a executar, então nada fica guardado
  if (typeof item !== "string" || !Number.isInteger(qtd) || qtd <= 0) {
    return problema(400, "formato", "item é texto e qtd é um inteiro positivo");
  }
  const id = `${pedido.cabecalhos["x-colonia"]} POST /reservas ${chave}`;
  const chaves = (d.chaves ??= {});
  const reg = chaves[id];
  if (reg) {
    return reg.impressao === pedido.corpoCru ? reg.resposta : problema(422, "chave-reusada", "Esta chave já foi usada com outro corpo");
  }
  let resposta;
  if ((d.estoque[item] ?? 0) < qtd) {
    resposta = problema(409, "estoque-insuficiente", `Só há ${d.estoque[item] ?? 0} ${item} em estoque`);
  } else {
    d.estoque[item] -= qtd; // conferir e baixar no mesmo passo
    const reserva = { id: ctx.novoId("res"), item, qtd };
    (d.reservas ??= []).push(reserva);
    resposta = { status: 201, corpo: reserva };
  }
  // a regra executou: o resultado, sucesso ou erro de negócio, fica com a chave
  chaves[id] = { impressao: pedido.corpoCru, resposta };
  return resposta;
}

function problema(status, tipo, titulo) {
  return { status, cabecalhos: { "Content-Type": "application/problem+json" },
           corpo: { type: `/erros/${tipo}`, title: titulo, status } };
}
'''

_EST = {"estoque": {"semente": 10}}
def _res(chave, qtd):
    return _req("POST", "/reservas", {"x-colonia": "ipe", "Idempotency-Key": chave}, {"item": "semente", "qtd": qtd})

_M04C_T4 = [
  {"nome": L("A repetição não baixa o estoque duas vezes", "The retry doesn't decrement stock twice"), "dados": _EST, "passos": [
    passo(_res("r-1", 6), {"status": 201, "campos": {"id": "res_1"}}),
    passo(_res("r-1", 6), {"status": 201, "campos": {"id": "res_1"}, "dados": {"estoque.semente": 4}})]},
  {"nome": L("Sem estoque: 409 e nada baixa", "Out of stock: 409 and nothing is decremented"), "dados": _EST, "passos": [
    passo(_res("r-1", 6), {"status": 201}),
    passo(_res("r-2", 6), {"status": 409, "dados": {"estoque.semente": 4}})]},
  {"nome": L("Mesma chave, outro corpo: 422", "Same key, different body: 422"), "dados": _EST, "passos": [
    passo(_res("r-1", 6), {"status": 201}),
    passo(_res("r-1", 7), {"status": 422, "dados": {"estoque.semente": 4}})]},
  {"nome": L("Erro de formato não queima a chave", "A format error doesn't burn the key"), "dados": _EST, "passos": [
    passo(_res("r-1", -3), {"status": 400, "dados": {"estoque.semente": 10}}),
    passo(_res("r-1", 3), {"status": 201, "dados": {"estoque.semente": 7}})]},
  {"nome": L("Erro de negócio fica guardado com a chave", "A business error is stored with the key"), "dados": _EST, "passos": [
    passo(_res("r-1", 12), {"status": 409}),
    passo(_req("POST", "/reposicoes", None, {"item": "semente", "qtd": 20}), {"status": 200, "dados": {"estoque.semente": 30}}),
    passo(_res("r-1", 12), {"status": 409, "dados": {"estoque.semente": 30}}),
    passo(_res("r-2", 12), {"status": 201, "dados": {"estoque.semente": 18}})]},
]

M.append(missao("m04c", 4, L("Oficina: o portão que não duplica", "Workshop: the gate that doesn't duplicate"), "ruth",
  L("Sábado, 9h. A Ruth fecha a bancada: \"Configurar vocês já sabem. Segunda o portão novo de POST /pedidos entra no ar, e quem escreve são vocês.\" A Colônia Ipê continua desistindo depois de 2,5 s e repetindo; a Estação Sul usa as mesmas chaves que a Ipê (folha-77, folha-78...), porque as duas copiaram o mesmo exemplo da documentação; e o painel de preços ainda deixa a aba velha do Tico gravar por cima da Ruth. A Ada deixa um recado no código: \"cada teste é um incidente que já aconteceu\".",
    "Saturday, 9:00. Ruth closes the workbench: \"You already know how to configure it. On Monday the new POST /pedidos gate goes live, and you're the ones writing it.\" Colônia Ipê still gives up after 2.5 s and retries; Estação Sul uses the same keys as Ipê (folha-77, folha-78...), because both copied the same example from the docs; and the price dashboard still lets Tico's stale tab overwrite Ruth. Ada leaves a note in the code: \"every test is an incident that has already happened\"."),
  L("Na oficina você escreve a função `tratar(pedido, ctx)` e o jogo confere pelo comportamento. A idempotência mora num registro por **(colônia, método, rota, chave)** com quatro peças: a **impressão** do corpo (aqui, o `corpoCru` exato), o **estado** (processando ou concluído), a **resposta** guardada e a hora de criação, que define o **prazo**. O registro é ocupado **antes** de executar, para outra réplica responder 409 em vez de executar de novo; no banco de verdade isso é um \"inserir se não existir\" atômico. Erro de formato não fica guardado (nada executou), mas erro de negócio fica: a repetição recebe o mesmo 409, como na Stripe. Na edição, o ETag é a versão; If-Match usa **comparação forte** e pode trazer uma lista.",
    "In the workshop you write the `tratar(pedido, ctx)` function and the game checks it by behaviour. Idempotency lives in one record per **(colony, method, route, key)** with four parts: the body **fingerprint** (here, the exact `corpoCru`), the **state** (processing or done), the stored **response** and the creation time, which sets the **expiry**. The record is claimed **before** executing, so another replica answers 409 instead of running it again; in a real database that's an atomic \"insert if absent\". A format error isn't stored (nothing ran), but a business error is: the retry gets the same 409, as at Stripe. For edits, the ETag is the version; If-Match uses **strong comparison** and may carry a list."),
  [termo(L("Registro de idempotência", "Idempotency record"), L("O que o servidor guarda por chave: impressão do corpo, estado, resposta e hora de criação.", "What the server stores per key: body fingerprint, state, response and creation time.")),
   termo(L("Ocupar a chave", "Claiming the key"), L("Gravar o registro como \"processando\" antes de executar, num passo atômico, para a repetição concorrente não executar de novo.", "Writing the record as \"processing\" before executing, in one atomic step, so a concurrent retry doesn't run it again.")),
   termo(L("Comparação forte", "Strong comparison"), L("Dois ETags casam só se nenhum for fraco (W/) e os textos forem idênticos. É a que o If-Match usa.", "Two ETags match only if neither is weak (W/) and the strings are identical. It's the one If-Match uses."))],
  [oficina(L("Escreva a primeira versão da idempotência em POST /pedidos. Sem Idempotency-Key, responda 400. A chave vale dentro de (colônia, método, rota): a mesma chave vinda de outra colônia é outra operação. Chave já vista devolve a resposta guardada (mesmo status, Location e corpo) sem criar pedido.",
       "Write the first version of idempotency on POST /pedidos. Without an Idempotency-Key, answer 400. The key is scoped to (colony, method, route): the same key from another colony is another operation. A key already seen returns the stored response (same status, Location and body) without creating an order."),
     _M04C_INI1, _M04C_T1, _M04C_SOL1,
     L("Guardar a resposta inteira faz a repetição ser indistinguível da primeira resposta, que o cliente perdeu. O identificador inclui a colônia: guardar só a chave faria a Estação Sul receber o pedido da Ipê. E um corpo igual com chave nova é uma compra nova, que só o cliente sabe distinguir.",
       "Storing the whole response makes the retry indistinguishable from the first response, which the client lost. The identifier includes the colony: storing the key alone would hand Ipê's order to Estação Sul. And an identical body with a new key is a new purchase, which only the client can tell apart."),
     [L("Onde você guarda as respostas para que o próximo pedido do mesmo teste as encontre?", "Where do you store responses so the next request in the same test finds them?"),
      L("Algo como ctx.dados.chaves[`${colonia} ${metodo} ${caminho} ${chave}`] = resposta.", "Something like ctx.dados.chaves[`${colonia} ${metodo} ${caminho} ${chave}`] = resposta.")],
     contexto=troca(L("Sexta, 18h02, de novo", "Friday, 18:02, again"),
       "POST /pedidos   x-colonia: ipe   Idempotency-Key: folha-77   {\"item\":\"semente\",\"qtd\":12}\n  → 201 Created  Location: /pedidos/ped_1      (a Ipê desistiu aos 2,5 s)\nPOST /pedidos   x-colonia: ipe   Idempotency-Key: folha-77   {\"item\":\"semente\",\"qtd\":12}\n  → ???\nPOST /pedidos   x-colonia: sul   Idempotency-Key: folha-77   {\"item\":\"semente\",\"qtd\":12}\n  → ???")),
   oficina(L("Agora o caso de produção. Use o formato de registro do comentário (outras réplicas gravam igual). Mesma chave com corpo diferente: 422. Primeira tentativa ainda processando: 409. A chave vale 24 h a partir da criação; depois disso, é como se nunca tivesse existido.",
       "Now the production case. Use the record format from the comment (other replicas write the same way). Same key with a different body: 422. First attempt still processing: 409. The key lasts 24 h from creation; after that, it's as if it never existed."),
     _M04C_INI2, _M04C_T2, _M04C_SOL2,
     L("A ordem importa: primeiro o prazo (registro vencido não vale nada), depois a impressão (corpo diferente é bug do cliente, 422), depois o estado (em andamento, 409, tente depois) e só então a resposta guardada. Devolver reg.resposta de um registro em andamento devolve undefined: o cliente recebe uma resposta vazia e acha que deu certo.",
       "Order matters: first the expiry (an expired record counts for nothing), then the fingerprint (a different body is a client bug, 422), then the state (in progress, 409, try later) and only then the stored response. Returning reg.resposta from an in-progress record returns undefined: the client gets an empty response and thinks it worked."),
     [L("Um registro com estado \"processando\" tem resposta guardada?", "Does a record in the \"processing\" state have a stored response?"),
      L("if (reg && ctx.agora() - reg.criadoEm < 24 * 3600 * 1000) { if (reg.impressao !== pedido.corpoCru) ...; if (reg.estado === \"processando\") ...; }", "if (reg && ctx.agora() - reg.criadoEm < 24 * 3600 * 1000) { if (reg.impressao !== pedido.corpoCru) ...; if (reg.estado === \"processando\") ...; }")]),
   escolha(L("No seu código, o registro é gravado como \"processando\" antes de criar o pedido. O Tico pergunta se dá para gravar só no fim, junto com a resposta. O que responder?", "In your code, the record is written as \"processing\" before creating the order. Tico asks whether it could be written only at the end, together with the response. What do you answer?"),
     [(L("Antes, para a outra réplica ver a chave ocupada e dar 409, com gravação atômica", "Before, so the other replica sees the key taken and answers 409, with an atomic write"), True,
       L("Isso: entre ler \"não existe\" e gravar no fim, uma repetição em outra réplica também lê \"não existe\" e cria o segundo pedido.", "Right: between reading \"absent\" and writing at the end, a retry on another replica also reads \"absent\" and creates the second order.")),
      (L("Tanto faz: o Node roda um pedido por vez, então dois tratar nunca se cruzam", "It makes no difference: Node runs one request at a time, so two tratar calls never overlap"), False,
       L("Vale para um processo e só até o primeiro await. A colônia roda 3 réplicas, cada uma com o seu processo.", "That holds for one process and only until the first await. The colony runs 3 replicas, each with its own process.")),
      (L("Antes, para devolver a resposta guardada se o processo morrer antes do commit", "Before, so the stored response can be returned if the process dies before commit"), False,
       L("Se morreu antes do commit, não há resposta nenhuma. O registro fica preso em \"processando\" e precisa de prazo ou limpeza.", "If it died before commit there's no response at all. The record stays stuck in \"processing\" and needs an expiry or cleanup."))],
     L("Ocupar a chave antes é o que transforma duas tentativas simultâneas em uma execução e um 409. Só funciona se a gravação for atômica (\"inserir se não existir\" ou restrição de unicidade): ler e depois gravar tem a mesma corrida do estoque do m04a.", "Claiming the key first is what turns two simultaneous attempts into one execution and one 409. It only works if the write is atomic (\"insert if absent\" or a uniqueness constraint): read-then-write has the same race as the stock in m04a."),
     [L("Pense em duas réplicas recebendo a mesma chave com 20 ms de diferença.", "Picture two replicas receiving the same key 20 ms apart."),
      L("O que cada uma lê se ninguém gravou nada ainda?", "What does each one read if nobody has written anything yet?")]),
   oficina(L("Feche o painel de preços com concorrência otimista. GET devolve o ETag \"v{versao}\". PUT sem If-Match: 428. Se nenhuma ETag do If-Match casar com a atual por comparação forte (o cliente pode mandar uma lista separada por vírgulas): 412 com o ETag atual, sem gravar. Se casar: grava, sobe a versão e devolve o ETag novo.",
       "Lock down the price dashboard with optimistic concurrency. GET returns the ETag \"v{versao}\". PUT without If-Match: 428. If no ETag in If-Match matches the current one by strong comparison (the client may send a comma-separated list): 412 with the current ETag, without writing. If one matches: write, bump the version and return the new ETag."),
     _M04C_INI3, _M04C_T3, _M04C_SOL3,
     L("A versão vem do registro, não do corpo: assim o ETag é forte e muda a cada gravação. W/\"v8\" é diferente de \"v8\" na comparação forte, então tirar o W/ do cabeçalho para \"fazer passar\" seria aceitar um validador que não garante nada. E o 412 leva o ETag atual para o cliente saber que precisa reler.",
       "The version comes from the record, not the body: that way the ETag is strong and changes on every write. W/\"v8\" differs from \"v8\" under strong comparison, so stripping the W/ from the header to \"make it pass\" would accept a validator that guarantees nothing. And the 412 carries the current ETag so the client knows it has to reread."),
     [L("Como transformar o texto \"v7\", \"v8\" numa lista para comparar?", "How do you turn the text \"v7\", \"v8\" into a list to compare?"),
      L("const etag = `\"v${produto.versao}\"`; const aceitas = ifMatch.split(\",\").map((s) => s.trim()); if (!aceitas.includes(etag)) ...", "const etag = `\"v${produto.versao}\"`; const aceitas = ifMatch.split(\",\").map((s) => s.trim()); if (!aceitas.includes(etag)) ...")])],
  oficina(L("Caso novo: POST /reservas reserva sementes do estoque com Idempotency-Key. Sem chave: 400. qtd que não é inteiro positivo: 400, e esse erro não fica guardado. Mesma chave com outro corpo: 422. Estoque insuficiente: 409 sem baixar nada, e esse resultado fica guardado com a chave (a repetição recebe 409 mesmo depois de uma reposição). Sucesso: 201 com a reserva, baixando o estoque uma vez só.",
       "New case: POST /reservas reserves seeds from stock with an Idempotency-Key. No key: 400. A qtd that isn't a positive integer: 400, and that error isn't stored. Same key with a different body: 422. Not enough stock: 409 without decrementing anything, and that result is stored with the key (the retry gets 409 even after a restock). Success: 201 with the reservation, decrementing stock only once."),
     _M04C_INI4, _M04C_T4, _M04C_SOL4,
     L("O que fica guardado com a chave é o **resultado de uma execução**. Formato inválido não chegou a executar, então o cliente corrige e reusa a chave. Estoque insuficiente executou a regra: a repetição devolve o mesmo 409, e quem quer tentar de novo depois da reposição faz uma operação nova, com chave nova. É o comportamento documentado pela Stripe.",
       "What gets stored with the key is **the result of an execution**. An invalid format never got to run, so the client fixes it and reuses the key. Insufficient stock did run the rule: the retry returns the same 409, and anyone who wants to try again after the restock makes a new operation, with a new key. That's the behaviour Stripe documents."),
     [L("Em que ponto do código a regra de negócio \"começou a executar\"? Guarde a partir dali.", "At what point in the code did the business rule \"start executing\"? Store from there on."),
      L("Valide o formato antes de olhar a chave; depois decida 409 ou 201 e grave chaves[id] = { impressao: pedido.corpoCru, resposta } nos dois casos.", "Validate the format before looking at the key; then decide 409 or 201 and write chaves[id] = { impressao: pedido.corpoCru, resposta } in both cases.")]),
  L("Escreva a idempotência como um registro por (cliente, rota, chave), ocupado antes de executar, com impressão, estado, resposta e prazo.", "Write idempotency as one record per (client, route, key), claimed before executing, with fingerprint, state, response and expiry."),
  [escolha(L("A mesma Idempotency-Key chega 25 h depois da primeira tentativa, com o prazo de 24 h. O que o servidor faz?", "The same Idempotency-Key arrives 25 h after the first attempt, with a 24 h expiry. What does the server do?"),
     [(L("Trata como chave nova e executa a operação", "Treats it as a new key and runs the operation"), True, L("Isso: vencido o prazo, o registro não vale mais. Por isso o prazo precisa cobrir a janela de reenvio do cliente.", "Right: once expired, the record no longer counts. That's why the expiry must cover the client's resend window.")),
      (L("Devolve a resposta guardada, que nunca expira", "Returns the stored response, which never expires"), False, L("Guardar para sempre faz o armazenamento crescer sem limite; o prazo existe por isso.", "Storing forever makes storage grow without limit; that's why the expiry exists.")),
      (L("Responde 409, porque a chave já foi usada", "Answers 409, because the key was already used"), False, L("409 é para tentativa ainda em andamento, não para chave vencida.", "409 is for an attempt still in progress, not for an expired key."))],
     L("Depois do prazo, a chave é desconhecida: o servidor executa de novo. O prazo é um acordo com o cliente.", "After the expiry, the key is unknown: the server runs it again. The expiry is an agreement with the client."),
     [L("O registro ainda está dentro do prazo?", "Is the record still within its expiry?"), L("25 h é mais que 24 h.", "25 h is more than 24 h.")]),
   escolha(L("POST /reservas falhou com 400 porque qtd veio como \"seis\". O cliente corrige para 6 e repete com a mesma chave. O que acontece?", "POST /reservas failed with 400 because qtd came as \"seis\". The client fixes it to 6 and retries with the same key. What happens?"),
     [(L("422, porque a chave foi usada com outro corpo", "422, because the key was used with another body"), False, L("Só se o 400 tivesse sido guardado; erro de formato não executou nada e não fica com a chave.", "Only if the 400 had been stored; a format error ran nothing and isn't kept with the key.")),
      (L("400 de novo, a resposta guardada da primeira vez", "400 again, the response stored the first time"), False, L("Isso prenderia o cliente num erro que ele já corrigiu.", "That would trap the client in an error it has already fixed.")),
      (L("A reserva é feita normalmente: 201", "The reservation goes through normally: 201"), True, L("Isso: o 400 não ocupou a chave, então a tentativa corrigida é a primeira execução.", "Right: the 400 didn't claim the key, so the corrected attempt is the first execution."))],
     L("Erro de formato acontece antes de executar e não fica guardado com a chave.", "A format error happens before execution and isn't stored with the key."),
     [L("A regra de negócio chegou a rodar no primeiro pedido?", "Did the business rule run on the first request?"), L("O que fica guardado é o resultado de uma execução.", "What's stored is the result of an execution.")])],
  resumo=L("Escrever no portão a idempotência com escopo, conflito e prazo, e a concorrência otimista do painel.", "Writing into the gate idempotency with scope, conflict and expiry, plus the dashboard's optimistic concurrency."),
  oficina=True))

# ======================= Mundo 5 · Identity =======================
M.append(missao("m05a", 5, L("Crachá na portaria", "A badge at the gate"), "ruth",
  L("Segunda, 07h40. GET /setores/estoque/relatorio devolve 403 para quem nem mandou token, e o app do turno trata 403 como \"sem permissão\" e desloga todo mundo. Ao mesmo tempo, uma operária desligada na sexta continuou baixando o relatório com um JWT que vale 7 dias. E o botão \"Excluir lote\" só some da tela de quem não é gerente; a rota DELETE /lotes/{id} aceita qualquer token válido. A Ruth suspira: \"Já vi esse trio três vezes.\"",
    "Monday, 07:40. GET /setores/estoque/relatorio returns 403 to callers who didn't even send a token, and the shift app treats 403 as \"no permission\" and logs everyone out. Meanwhile, a worker let go on Friday kept downloading the report with a JWT valid for 7 days. And the \"Delete batch\" button only disappears from non-managers' screens; the DELETE /lotes/{id} route accepts any valid token. Ruth sighs: \"I've seen this trio three times.\""),
  L("**Autenticação** responde \"quem é você?\"; **autorização**, \"o que você pode fazer?\". **401 Unauthorized** quer dizer \"não sei quem você é\" (credencial ausente, inválida ou expirada) e precisa vir com **WWW-Authenticate**, que diz o esquema esperado; **403 Forbidden** quer dizer \"sei quem você é, e a resposta é não\": autenticar de novo não muda nada. Um token **bearer** (RFC 6750) vale para quem o tiver em mãos, por isso o access token dura minutos e um **refresh token**, mais protegido, emite outro. Um JWT é conferido pela assinatura sem consultar o banco: rápido, mas difícil de revogar antes do exp. Uma sessão em cookie fica no servidor e se revoga apagando. Conferir a assinatura não basta: o servidor fixa o algoritmo, confere `iss`, `aud`, `exp` e `nbf` e escolhe a chave pelo `kid`. Apps e SPAs com login de usuário usam **authorization code com PKCE**; o OAuth 2.1 aboliu o implicit e o password grant. E toda checagem que importa acontece **no servidor**: o cliente só esconde botões.",
    "**Authentication** answers \"who are you?\"; **authorisation**, \"what may you do?\". **401 Unauthorized** means \"I don't know who you are\" (credential missing, invalid or expired) and must come with **WWW-Authenticate**, stating the expected scheme; **403 Forbidden** means \"I know who you are, and the answer is no\": authenticating again changes nothing. A **bearer** token (RFC 6750) works for whoever holds it, so the access token lasts minutes and a better-protected **refresh token** issues a new one. A JWT is checked by its signature without querying the database: fast, but hard to revoke before exp. A cookie session lives on the server and is revoked by deleting it. Checking the signature isn't enough: the server pins the algorithm, checks `iss`, `aud`, `exp` and `nbf` and picks the key by `kid`. Apps and SPAs with user login use **authorization code with PKCE**; OAuth 2.1 dropped the implicit and password grants. And every check that matters happens **on the server**: the client only hides buttons."),
  [termo(L("401 com WWW-Authenticate", "401 with WWW-Authenticate"), L("Credencial ausente ou inválida; o cabeçalho diz como se autenticar.", "Credential missing or invalid; the header says how to authenticate.")),
   termo(L("403", "403"), L("Identidade conhecida, permissão negada.", "Identity known, permission denied.")),
   termo(L("Token bearer", "Bearer token"), L("Quem apresenta o token é tratado como o dono; por isso ele dura pouco.", "Whoever presents the token is treated as its owner; that's why it is short-lived.")),
   termo(L("Refresh token", "Refresh token"), L("Credencial de vida longa, usada só para obter novos access tokens.", "A long-lived credential used only to obtain new access tokens."))],
  [escolha(L("O token expirou. Que cabeçalho a resposta 401 deve trazer?", "The token has expired. Which header should the 401 response carry?"),
     [(L("WWW-Authenticate: Basic realm=\"atlas\"", "WWW-Authenticate: Basic realm=\"atlas\""), False,
       L("Esquema errado: o navegador abre uma janela de usuário e senha e o app não sabe que deve renovar o token.", "Wrong scheme: the browser pops up a username and password box and the app doesn't know to refresh the token.")),
      (L("WWW-Authenticate: Bearer error=\"invalid_token\"", "WWW-Authenticate: Bearer error=\"invalid_token\""), True,
       L("Isso: esquema Bearer e o código de erro da RFC 6750; o app sabe que deve usar o refresh token.", "Right: Bearer scheme and RFC 6750's error code; the app knows to use the refresh token.")),
      (L("Nenhum; o corpo {\"erro\":\"expirado\"} já explica", "None; the body {\"erro\":\"expirado\"} already explains it"), False,
       L("A RFC 9110 exige WWW-Authenticate em todo 401, e bibliotecas cliente leem o cabeçalho, não o seu corpo.", "RFC 9110 requires WWW-Authenticate on every 401, and client libraries read the header, not your body."))],
     L("Todo 401 traz **WWW-Authenticate** com o esquema. Para tokens bearer, a RFC 6750 define error=\"invalid_token\" (expirado, revogado, malformado), e pode-se somar error_description legível.", "Every 401 carries **WWW-Authenticate** with the scheme. For bearer tokens, RFC 6750 defines error=\"invalid_token\" (expired, revoked, malformed), and a readable error_description may be added."),
     [L("Qual esquema de autenticação a colônia usa?", "Which authentication scheme does the colony use?"), L("A RFC 6750 tem um valor de error para token inválido ou expirado.", "RFC 6750 has an error value for an invalid or expired token.")],
     contexto=troca(L("O app recebe", "The app receives"), "GET /setores/estoque/relatorio\nAuthorization: Bearer eyJhbGciOi...   (exp: 07:37)\n\nHTTP/1.1 401 Unauthorized\n???")),
   numero(L("Um JWT foi emitido às 09:20 com validade de 60 min. A operária foi desligada e a conta desativada às 10:00. Se a API só confere assinatura e exp, por quantos minutos o token dela ainda funciona?", "A JWT was issued at 09:20 valid for 60 min. The worker was let go and the account disabled at 10:00. If the API only checks signature and exp, for how many minutes does her token still work?"),
     20, L("Expira às 09:20 + 60 = 10:20; das 10:00 às 10:20 são **20 minutos**. Com o JWT de 7 dias do caso de segunda, a janela era de dias. Quanto mais longo o access token, maior o estrago de um token que deveria estar morto.", "It expires at 09:20 + 60 = 10:20; from 10:00 to 10:20 is **20 minutes**. With Monday's 7-day JWT, the window was days. The longer the access token, the bigger the damage from a token that should be dead."),
     [L("Quando o token expira?", "When does the token expire?"), L("10:20 menos 10:00.", "10:20 minus 10:00.")], unidade=L("min", "min"), tolerancia=0.1,
     dica_erro=L("Desativar a conta não muda o exp do token já emitido.", "Disabling the account doesn't change the exp of a token already issued.")),
   multipla(L("A colônia vai trocar a validação caseira de JWT por uma correta. Marque o que o servidor **deve** fazer com cada token que chega.", "The colony is replacing its home-made JWT validation with a proper one. Tick what the server **must** do with every incoming token."),
     [(L("Aceitar só o algoritmo esperado (RS256), seja qual for o alg do cabeçalho", "Accept only the expected algorithm (RS256), whatever the header's alg says"), True),
      (L("Conferir iss (quem emitiu) e aud (para qual API o token foi feito)", "Check iss (who issued it) and aud (which API it was made for)"), True),
      (L("Conferir exp e nbf com tolerância de relógio de alguns segundos", "Check exp and nbf with a clock leeway of a few seconds"), True),
      (L("Escolher a chave pública pelo kid, num JWKS guardado em cache", "Pick the public key by kid, from a cached JWKS"), True),
      (L("Usar o alg que vier no cabeçalho, para aceitar qualquer emissor", "Use whatever alg the header gives, to accept any issuer"), False),
      (L("Dispensar o aud quando a assinatura confere com a chave da colônia", "Skip aud when the signature matches the colony's key"), False),
      (L("Dar 24 h de tolerância no exp, para ninguém cair por relógio errado", "Allow 24 h of leeway on exp, so nobody drops out over a wrong clock"), False)],
     L("A assinatura só prova que **alguém com a chave** assinou; o resto é você que confere. O `alg` vem no cabeçalho, escrito pelo atacante: `alg: none` e a troca RS256→HS256 (a chave pública vira segredo HMAC) são ataques clássicos, por isso o algoritmo é fixo. Sem `aud`, um token que o mesmo servidor de autorização emitiu para o serviço de tarefas abre o relatório. `exp` e `nbf` levam folga de segundos, nunca horas. E a chave vem do JWKS pelo `kid`, com cache e nova busca quando aparece um kid desconhecido, para a rotação de chaves não derrubar ninguém.", "The signature only proves that **someone with the key** signed it; the rest is yours to check. The `alg` sits in the header, written by the attacker: `alg: none` and RS256→HS256 confusion (the public key becomes an HMAC secret) are classic attacks, so the algorithm is pinned. Without `aud`, a token the same authorisation server issued for the tasks service opens the report. `exp` and `nbf` get a leeway of seconds, never hours. And the key comes from the JWKS by `kid`, cached and re-fetched when an unknown kid appears, so key rotation doesn't lock anyone out."),
     [L("Quais partes do token o atacante escreve antes de a assinatura ser conferida?", "Which parts of the token does the attacker write before the signature is checked?"), L("O alg está no cabeçalho. E o aud diz para quem o token foi emitido.", "The alg is in the header. And aud says who the token was issued for.")]),
   escolha(L("A colônia tem um painel web no mesmo domínio da API e uma integração servidor a servidor com a Colônia Ipê. Como autenticar cada um?", "The colony has a web dashboard on the API's domain and a server-to-server integration with Colônia Ipê. How should each one authenticate?"),
     [(L("JWT no localStorage para os dois, porque é stateless", "JWT in localStorage for both, because it's stateless"), False,
       L("Qualquer XSS lê o localStorage, e o JWT continua difícil de revogar.", "Any XSS can read localStorage, and the JWT is still hard to revoke.")),
      (L("Cookie de sessão para os dois, inclusive o servidor da Ipê", "Session cookie for both, including Ipê's server")
       , False, L("Entre servidores não há navegador: cookie e proteção CSRF não fazem sentido ali.", "There's no browser between servers: cookies and CSRF protection make no sense there.")),
      (L("Painel: cookie HttpOnly; Ipê: token de vida curta", "Dashboard: HttpOnly cookie; Ipê: short-lived token"), True,
       L("Isso: o cookie HttpOnly não é lido por JavaScript e a sessão se revoga no servidor; a integração usa token OAuth (client credentials) que expira rápido.", "Right: an HttpOnly cookie can't be read by JavaScript and the session is revoked server-side; the integration uses an OAuth token (client credentials) that expires quickly."))],
     L("Não existe vencedor universal. **Sessão em cookie** combina com navegador no mesmo domínio: HttpOnly impede que um XSS leia o cookie (mas não que ele faça pedidos como a pessoa), SameSite e token anti-CSRF protegem de CSRF, revogar é apagar a sessão. **Token bearer** combina com máquinas e apps nativos, desde que dure pouco.", "There's no universal winner. A **cookie session** suits a browser on the same domain: HttpOnly stops XSS from reading the cookie (though not from making requests as the user), SameSite and an anti-CSRF token protect against CSRF, and revoking means deleting the session. A **bearer token** suits machines and native apps, as long as it's short-lived."),
     [L("Quem é o cliente em cada caso: um navegador ou um servidor?", "Who is the client in each case: a browser or a server?"), L("Cookies são um mecanismo do navegador.", "Cookies are a browser mechanism.")]),
   escolha(L("A Estação Sul vai lançar um app de celular em que cada operária entra com a própria conta da colônia. Qual fluxo OAuth o app deve usar?", "South Station is launching a mobile app where each worker signs in with their own colony account. Which OAuth flow should the app use?"),
     [(L("Password grant: o app pede usuário e senha e troca por token", "Password grant: the app asks for username and password and swaps them for a token"), False,
       L("O app vê e pode guardar a senha, e não há como usar MFA nem login único. O OAuth 2.1 removeu esse fluxo.", "The app sees, and may store, the password, and there's no room for MFA or single sign-on. OAuth 2.1 removed this flow.")),
      (L("Implicit: o token volta direto no fragmento da URL de retorno", "Implicit: the token comes straight back in the redirect URL fragment"), False,
       L("O token passa pela URL, onde vaza em histórico, logs e outros apps, e nada o vincula a quem pediu. O OAuth 2.1 removeu esse fluxo.", "The token travels in the URL, where it leaks into history, logs and other apps, and nothing binds it to whoever asked. OAuth 2.1 removed this flow.")),
      (L("Authorization code com PKCE, no navegador do sistema", "Authorization code with PKCE, in the system browser"), True,
       L("Isso. O app nunca vê a senha, e o PKCE amarra o código ao app que começou o login: quem interceptar o redirect não consegue trocar o código por token.", "Right. The app never sees the password, and PKCE binds the code to the app that started the login: whoever intercepts the redirect can't swap the code for a token."))],
     L("App nativo e SPA são **clientes públicos**: não guardam segredo, porque qualquer um extrai o binário ou lê o JavaScript. O fluxo é **authorization code com PKCE** (RFC 7636): o app gera um `code_verifier` aleatório, manda o hash dele (`code_challenge`, método S256) no início e o verifier na troca do código. O OAuth 2.1 torna o PKCE obrigatório. Client credentials, do caso da Ipê, é só para servidor sem usuário.", "Native apps and SPAs are **public clients**: they can't keep a secret, because anyone can extract the binary or read the JavaScript. The flow is **authorization code with PKCE** (RFC 7636): the app generates a random `code_verifier`, sends its hash (`code_challenge`, S256 method) at the start and the verifier when exchanging the code. OAuth 2.1 makes PKCE mandatory. Client credentials, from the Ipê case, is only for servers with no user."),
     [L("Num app instalado no celular, dá para esconder um segredo de cliente?", "In an app installed on a phone, can you hide a client secret?"), L("Procure o fluxo em que o app nunca vê a senha e o código só serve para quem começou o login.", "Look for the flow where the app never sees the password and the code only works for whoever started the login.")]),
   escolha(L("A API faz rotação de refresh token: cada uso devolve um refresh novo e invalida o antigo. Chega um refresh token que já foi usado e trocado. O que fazer?", "The API rotates refresh tokens: each use returns a new refresh token and invalidates the old one. A refresh token arrives that was already used and swapped. What should happen?"),
     [(L("Emitir tokens novos, pois o refresh é legítimo", "Issue new tokens, since the refresh token is genuine"), False,
       L("Alguém tem uma cópia: ou o ladrão ou o dono está usando um token velho. Emitir de novo entrega a conta ao ladrão.", "Someone has a copy: either the thief or the owner is using an old token. Issuing again hands the account to the thief.")),
      (L("Revogar toda a família de tokens dessa sessão e exigir login", "Revoke the whole token family for that session and require login"), True,
       L("Isso: reuso de refresh já trocado é sinal de roubo; derrubar a família corta o ladrão, ao custo de um login do dono.", "Right: reuse of a swapped refresh token signals theft; killing the family cuts off the thief, at the cost of one login for the owner.")),
      (L("Responder 429 e deixar tentar de novo em 1 minuto", "Answer 429 and allow another try in 1 minute"), False,
       L("Não é excesso de pedidos; esperar não torna o token velho válido nem resolve o vazamento.", "This isn't too many requests; waiting doesn't make the old token valid or fix the leak."))],
     L("Com rotação, cada refresh token vale **uma vez**. Se um já trocado reaparece, há duas cópias circulando, e o servidor não sabe qual é a do dono: revoga a família inteira. A RFC 9700 e o OAuth 2.1 exigem isso (ou refresh token restrito ao remetente, com DPoP ou mTLS) para clientes públicos, como apps e SPAs. Na prática, muitos servidores dão alguns segundos de tolerância para a corrida legítima de duas abas.", "With rotation, each refresh token works **once**. If a swapped one reappears, two copies are in circulation and the server can't tell which is the owner's: it revokes the whole family. RFC 9700 and OAuth 2.1 require this (or a sender-constrained refresh token, via DPoP or mTLS) for public clients such as apps and SPAs. In practice, many servers allow a few seconds' grace for the legitimate race between two tabs."),
     [L("Como um token já trocado pode aparecer de novo?", "How can an already swapped token show up again?"), L("Alguém guardou uma cópia.", "Someone kept a copy.")]),
   bancada(L("Ajuste a portaria da rota de relatórios para que o app reaja certo e ninguém sem papel leia os dados.", "Set up the reports route's gate so the app reacts correctly and nobody without the role reads the data."),
     [("sem_token", L("Pedido sem token", "Request without a token"),
       [("403", L("403 Forbidden", "403 Forbidden")), ("401", L("401 sem cabeçalho", "401 with no header")), ("401www", L("401 com WWW-Authenticate: Bearer", "401 with WWW-Authenticate: Bearer"))]),
      ("expirado", L("Token expirado", "Expired token"),
       [("aceitar", L("aceitar (tolerância de 24 h)", "accept (24 h leeway)")), ("401", L("401 com error=\"invalid_token\"", "401 with error=\"invalid_token\"")), ("403", L("403 Forbidden", "403 Forbidden"))]),
      ("sem_papel", L("Token válido sem papel de gerente", "Valid token without manager role"),
       [("200", L("200 (o app já esconde o botão)", "200 (the app already hides the button)")), ("401", L("401 Unauthorized", "401 Unauthorized")), ("403", L("403 Forbidden", "403 Forbidden"))])],
     {"sem_token": "403", "expirado": "aceitar", "sem_papel": "200"},
     [teste(L("Sem token", "No token"), "GET /setores/estoque/relatorio",
        [caso({"sem_token": "401www"}, "401 Unauthorized\nWWW-Authenticate: Bearer realm=\"atlas\"", True),
         caso({"sem_token": "401"}, L("401 Unauthorized (sem WWW-Authenticate) · a biblioteca do app não sabe qual esquema usar e falha", "401 Unauthorized (no WWW-Authenticate) · the app's library doesn't know which scheme to use and fails"), False),
         caso({}, L("403 Forbidden · o app mostra \"sem permissão\" e desloga", "403 Forbidden · the app shows \"no permission\" and logs out"), False)]),
      teste(L("Token expirado há 3 min", "Token expired 3 min ago"), "GET /setores/estoque/relatorio\nAuthorization: Bearer eyJ...(exp 07:37)",
        [caso({"expirado": "401"}, L("401 Unauthorized\nWWW-Authenticate: Bearer error=\"invalid_token\" · o app renova com o refresh e repete", "401 Unauthorized\nWWW-Authenticate: Bearer error=\"invalid_token\" · the app refreshes and retries"), True),
         caso({"expirado": "403"}, L("403 Forbidden · o app desloga a gerente no meio do turno", "403 Forbidden · the app logs the manager out mid-shift"), False),
         caso({}, L("200 OK · relatório entregue a um token que deveria estar morto (a operária desligada também entra)", "200 OK · report handed to a token that should be dead (the dismissed worker gets in too)"), False)]),
      teste(L("Operária sem papel, via curl", "Worker without the role, via curl"), "GET /setores/estoque/relatorio\nAuthorization: Bearer eyJ...(papel: operaria)",
        [caso({"sem_papel": "403"}, "403 Forbidden · {\"type\": \"/erros/papel-insuficiente\"}", True),
         caso({"sem_papel": "401"}, L("401 Unauthorized · o app renova o token, repete, recebe 401 de novo: laço de refresh", "401 Unauthorized · the app refreshes, retries, gets 401 again: refresh loop"), False),
         caso({}, L("200 OK · salários do setor de estoque entregues: o curl não sabe que o botão estava escondido", "200 OK · stock sector salaries delivered: curl doesn't know the button was hidden"), False)]),
      teste(L("Gerente com token válido", "Manager with a valid token"), "GET /setores/estoque/relatorio\nAuthorization: Bearer eyJ...(papel: gerente)",
        [caso({}, "200 OK · relatorio-estoque-2026-12.json", True)])],
     {"sem_token": "401www", "expirado": "401", "sem_papel": "403"},
     L("O código guia a reação do cliente. Sem token ou token expirado: **401 com WWW-Authenticate**, e o app autentica ou renova. Identificado mas sem papel: **403**, e o app mostra \"sem permissão\" sem tentar renovar. Esconder o botão não protege nada: a rota tem que recusar.", "The code drives the client's reaction. No token or an expired token: **401 with WWW-Authenticate**, and the app authenticates or refreshes. Identified but lacking the role: **403**, and the app shows \"no permission\" without trying to refresh. Hiding the button protects nothing: the route itself must refuse."),
     [L("Para cada teste, pergunte: um login novo resolveria?", "For each test, ask: would a fresh login fix it?"), L("Leia o que o app faz com cada resposta errada: deslogar, laço de refresh, vazamento.", "Read what the app does with each wrong response: logging out, refresh loop, leak.")]),
   bancada(L("Configure o validador de JWT da rota de relatórios. Ele precisa recusar tokens forjados ou de outra API sem derrubar quem tem token legítimo.", "Configure the reports route's JWT validator. It must reject forged tokens or tokens for another API without locking out anyone with a legitimate token."),
     [("alg", L("Algoritmo", "Algorithm"),
       [("cabecalho", L("o que vier no alg do token", "whatever the token's alg says")), ("rs256", L("só RS256", "RS256 only"))]),
      ("aud", L("Emissor e público", "Issuer and audience"),
       [("ignorar", L("só a assinatura", "signature only")), ("conferir", L("exigir iss = auth.atlas e aud = api.atlas", "require iss = auth.atlas and aud = api.atlas"))]),
      ("folga", L("Tolerância de relógio em exp e nbf", "Clock leeway on exp and nbf"),
       [("0", L("0 s", "0 s")), ("60", L("60 s", "60 s")), ("24h", L("24 h", "24 h"))]),
      ("chave", L("Chave de verificação", "Verification key"),
       [("fixa", L("chave pública fixa no código", "public key hard-coded")), ("jwks", L("pelo kid, num JWKS em cache", "by kid, from a cached JWKS"))])],
     {"alg": "cabecalho", "aud": "ignorar", "folga": "24h", "chave": "fixa"},
     [teste(L("Token forjado: alg HS256, assinado com a chave pública da colônia", "Forged token: alg HS256, signed with the colony's public key"), "GET /setores/estoque/relatorio\nAuthorization: Bearer eyJhbGciOiJIUzI1NiJ9...(papel: gerente)",
        [caso({"alg": "rs256"}, "401 Unauthorized\nWWW-Authenticate: Bearer error=\"invalid_token\", error_description=\"alg not allowed\"", True),
         caso({}, L("200 OK · salários entregues · a biblioteca usou HS256 porque o token pediu, e a chave pública, que está na documentação, virou segredo HMAC", "200 OK · salaries delivered · the library used HS256 because the token asked, and the public key, which is in the docs, became the HMAC secret"), False)]),
      teste(L("Token legítimo do serviço de tarefas (aud: tarefas.atlas)", "Genuine token for the tasks service (aud: tarefas.atlas)"), "GET /setores/estoque/relatorio\nAuthorization: Bearer eyJ...(iss: auth.atlas, aud: tarefas.atlas)",
        [caso({"aud": "conferir"}, "401 Unauthorized\nWWW-Authenticate: Bearer error=\"invalid_token\", error_description=\"invalid audience\"", True),
         caso({}, L("200 OK · relatório entregue a um token feito para outra API · quem invadir o serviço de tarefas lê salários", "200 OK · report handed to a token made for another API · whoever breaks into the tasks service reads salaries"), False)]),
      teste(L("Relógio do emissor 20 s adiantado (nbf 20 s no futuro)", "Issuer's clock 20 s fast (nbf 20 s in the future)"), "GET /setores/estoque/relatorio\nAuthorization: Bearer eyJ...(nbf: 07:40:20, agora: 07:40:00)",
        [caso({"folga": "0"}, L("401 Unauthorized · token ainda não válido · 4% dos logins falham no primeiro pedido e o app entra em laço de refresh", "401 Unauthorized · token not yet valid · 4% of logins fail on the first request and the app enters a refresh loop"), False),
         caso({}, "200 OK · relatorio-estoque-2026-12.json", True)]),
      teste(L("Token expirado há 3 h", "Token expired 3 h ago"), "GET /setores/estoque/relatorio\nAuthorization: Bearer eyJ...(exp: 04:40)",
        [caso({"folga": "24h"}, L("200 OK · um token morto há 3 h ainda abre o relatório (o da operária desligada também)", "200 OK · a token dead for 3 h still opens the report (so does the dismissed worker's)"), False),
         caso({}, "401 Unauthorized\nWWW-Authenticate: Bearer error=\"invalid_token\"", True)]),
      teste(L("06:00: rotação de chave, tokens novos com kid atlas-2026-12", "06:00: key rotation, new tokens with kid atlas-2026-12"), "GET /setores/estoque/relatorio\nAuthorization: Bearer eyJ...(kid: atlas-2026-12)",
        [caso({"chave": "jwks"}, L("200 OK · kid desconhecido no cache, JWKS buscado de novo uma vez, chave nova em uso", "200 OK · kid not in cache, JWKS fetched again once, new key in use"), True),
         caso({}, L("401 invalid_token para todo token emitido depois das 06:00 · login quebrado até alguém publicar uma versão nova", "401 invalid_token for every token issued after 06:00 · login broken until someone ships a new version"), False)])],
     {"alg": "rs256", "aud": "conferir", "folga": "60", "chave": "jwks"},
     L("Cada campo fecha um ataque real. O **alg** vem do token, ou seja, do atacante: fixe o algoritmo. **iss** e **aud** impedem que um token válido de outro emissor ou de outra API abra esta. A **folga** cobre relógios desalinhados em segundos: 0 s derruba logins legítimos, 24 h ressuscita tokens mortos. E a chave vem do **JWKS pelo kid**, com cache e nova busca quando aparece um kid desconhecido, para que a rotação de chaves passe despercebida.", "Each field closes off a real attack. The **alg** comes from the token, in other words from the attacker: pin the algorithm. **iss** and **aud** stop a valid token from another issuer or another API opening this one. The **leeway** covers clocks that drift by seconds: 0 s locks out legitimate logins, 24 h brings dead tokens back to life. And the key comes from the **JWKS by kid**, cached and re-fetched when an unknown kid appears, so key rotation goes unnoticed."),
     [L("Leia cada falha: o que o atacante, ou o relógio, controlou em cada token?", "Read each failure: what did the attacker, or the clock, control in each token?"), L("A folga certa aceita 20 s de relógio adiantado e recusa 3 h de expiração.", "The right leeway accepts a clock 20 s fast and rejects a token 3 h past expiry.")])],
  escolha(L("A operária desligada levou o celular com o app, e o relatório tem dados de salário. O access token é um JWT de 15 min e o refresh fica guardado no servidor. Como cortar o acesso agora?", "The dismissed worker took her phone with the app, and the report contains salary data. The access token is a 15-min JWT and the refresh token is stored on the server. How do you cut off access now?"),
     [(L("Nada: em 15 minutos o JWT expira sozinho", "Nothing: the JWT expires by itself within 15 minutes"), False,
       L("Com o refresh ainda válido, o app dela emite um novo access token e segue entrando indefinidamente.", "With the refresh token still valid, her app issues a new access token and keeps getting in indefinitely.")),
      (L("Trocar a chave de assinatura de todos os tokens", "Rotate the signing key for every token"), False,
       L("Funciona, mas desloga a colônia inteira para resolver uma pessoa; é medida de emergência para chave vazada.", "It works, but logs the whole colony out to deal with one person; it's an emergency measure for a leaked key.")),
      (L("Revogar o refresh e bloquear o jti até expirar", "Revoke the refresh token and deny the jti until exp"), True,
       L("Isso: sem refresh, ela não renova; a lista de bloqueio cobre os minutos que restam e se esvazia sozinha no exp.", "Right: without the refresh token she can't renew; the denylist covers the remaining minutes and empties itself at exp."))],
     L("JWT curto + refresh revogável no servidor é o meio-termo comum. Para corte imediato, uma **lista de bloqueio por jti** com prazo igual ao exp restante custa pouco: ela só guarda tokens revogados e ainda não expirados.", "A short JWT + a refresh token revocable on the server is the common middle ground. For an immediate cut, a **denylist by jti** with a lifetime equal to the remaining exp costs little: it only holds revoked tokens that haven't expired yet."),
     [L("O que permite que o app dela continue ganhando tokens novos?", "What lets her app keep getting new tokens?"), L("Corte a renovação e cubra os minutos que faltam do token atual.", "Cut off renewal and cover the remaining minutes of the current token.")]),
  L("401 é \"quem é você?\", 403 é \"não pode\"; e quem decide é sempre o servidor.", "401 is \"who are you?\", 403 is \"you may not\"; and the server always decides."),
  [escolha(L("Token válido, mas sem o escopo pedido. Qual código?", "Valid token, but missing the required scope. Which code?"),
     [(L("401 com error=\"invalid_token\"", "401 with error=\"invalid_token\""), False, L("O token é válido; renovar não adiciona escopo.", "The token is valid; refreshing won't add a scope.")),
      (L("404 Not Found, para esconder a rota", "404 Not Found, to hide the route exists"), False, L("A rota existe e o chamador sabe disso.", "The route exists and the caller knows it.")),
      (L("403 com error=\"insufficient_scope\"", "403 with error=\"insufficient_scope\""), True, L("Isso: é o que a RFC 6750 define.", "Right: that's what RFC 6750 defines."))],
     L("Escopo insuficiente é autorização: **403**, error=\"insufficient_scope\".", "Insufficient scope is authorisation: **403**, error=\"insufficient_scope\"."),
     [L("O servidor sabe quem é?", "Does the server know who it is?"), L("Então não é 401.", "So it isn't 401.")]),
   escolha(L("O app esconde o botão \"Excluir lote\" para operárias. Isso basta?", "The app hides the \"Delete batch\" button from workers. Is that enough?"),
     [(L("Basta, se o app for o único cliente oficial", "Yes, if the app is the only official client"), False, L("Qualquer um chama a rota com curl e o próprio token.", "Anyone can call the route with curl and their own token.")),
      (L("Não: a rota precisa conferir o papel no servidor", "No: the route must check the role on the server"), True, L("Isso: o botão é conforto, a regra é do servidor.", "Right: the button is convenience; the rule belongs to the server.")),
      (L("Basta, se o token estiver dentro do prazo", "Yes, if the token hasn't expired"), False, L("Token válido diz quem é, não o que pode.", "A valid token says who you are, not what you may do."))],
     L("Checagem no cliente é experiência, não segurança.", "Client-side checks are user experience, not security."),
     [L("Quem mais pode chamar a rota além do app?", "Who else can call the route besides the app?"), L("curl não tem botão.", "curl has no buttons.")])],
  resumo=L("A portaria confunde 401 com 403, aceita tokens que deveriam estar mortos e confia no botão escondido.", "The gate mixes up 401 and 403, accepts tokens that should be dead and trusts the hidden button.")))

M.append(missao("m05b", 5, L("A colônia vizinha lendo nossos pedidos", "The neighbouring colony reading our orders"), "ada",
  L("Um parceiro da Colônia Ipê trocou um trecho da URL: de GET /colonias/ipe/pedidos/4511 para GET /colonias/atlas/pedidos/4512, e recebeu um pedido da Atlas com o endereço da câmara de estoque. Depois tentou DELETE /pedidos/4512 e conseguiu: a rota de administração só conferia se o token era válido. A Ada abre o log: 1.900 GETs em ids sequenciais em 4 minutos, todos com 200.",
    "A partner from Colônia Ipê changed part of the URL: from GET /colonias/ipe/pedidos/4511 to GET /colonias/atlas/pedidos/4512, and got an Atlas order with the stock chamber's address. Then they tried DELETE /pedidos/4512 and it worked: the admin route only checked that the token was valid. Ada opens the log: 1,900 GETs on sequential ids in 4 minutes, all returning 200."),
  L("**BOLA** (Broken Object Level Authorization, OWASP API1:2023, também chamado IDOR) é a API entregar ou alterar um objeto sem conferir se ele pertence a quem pede. **BFLA** (Broken Function Level Authorization, API5:2023) é deixar alguém chamar uma função para a qual não tem papel. A defesa é autorizar **cada objeto e cada função** no servidor. Num sistema com várias colônias (multi-tenant), o filtro de colônia vem do **token** (claim assinada), nunca do parâmetro da URL, do corpo ou de um cabeçalho do cliente. **Escopos** OAuth limitam o que cada token pode fazer: dê o mínimo necessário. E quando o objeto é de outra colônia, responder **404** em vez de 403 não confirma que ele existe (a RFC 9110 permite isso).",
    "**BOLA** (Broken Object Level Authorization, OWASP API1:2023, also called IDOR) is an API returning or changing an object without checking that it belongs to the caller. **BFLA** (Broken Function Level Authorization, API5:2023) is letting someone call a function their role doesn't allow. The defence is to authorise **every object and every function** on the server. In a system with many colonies (multi-tenant), the colony filter comes from the **token** (a signed claim), never from the URL parameter, the body or a client header. OAuth **scopes** limit what each token can do: grant the minimum. And when the object belongs to another colony, answering **404** instead of 403 avoids confirming that it exists (RFC 9110 allows this)."),
  [termo(L("BOLA / IDOR", "BOLA / IDOR"), L("Acessar objeto alheio trocando um identificador; OWASP API1:2023.", "Accessing someone else's object by changing an identifier; OWASP API1:2023.")),
   termo(L("BFLA", "BFLA"), L("Chamar uma função sem ter o papel para ela; OWASP API5:2023.", "Calling a function without the role for it; OWASP API5:2023.")),
   termo(L("Escopo", "Scope"), L("Permissão declarada no token, como pedidos:ler, que limita o que ele pode fazer.", "A permission declared in the token, such as pedidos:ler, limiting what it can do.")),
   termo(L("Multi-colônia", "Multi-tenant"), L("Vários clientes no mesmo sistema; cada dado pertence a uma colônia e só ela o vê.", "Many customers on one system; each piece of data belongs to one colony and only it can see it."))],
  [escolha(L("Qual é a falha no GET que devolveu o pedido da Atlas para a Ipê?", "What's the flaw in the GET that returned Atlas's order to Ipê?"),
     [(L("Autenticação quebrada: o token da Ipê deve ter vazado", "Broken authentication: Ipê's token must have leaked"), False,
       L("O token era legítimo e da Ipê. O problema é o que a API deixou esse token ver.", "The token was genuine and Ipê's. The problem is what the API let that token see.")),
      (L("BOLA: buscou pelo id sem conferir o dono", "BOLA: fetched by id with no owner check"), True,
       L("Isso: a API conferiu quem era, mas não se o objeto era dela.", "Right: the API checked who it was, but not whether the object was theirs.")),
      (L("IDs sequenciais: trocar por UUID resolve o problema", "Sequential ids: switching to UUIDs fixes the problem"), False,
       L("UUID dificulta adivinhar, mas ids vazam em links, logs e e-mails. Sem checagem de dono, o furo continua.", "UUIDs make guessing harder, but ids leak through links, logs and emails. Without an owner check, the hole remains."))],
     L("É **BOLA**, o primeiro do OWASP API Top 10 2023. Ids imprevisíveis são uma camada extra, não a defesa: a defesa é que toda busca por objeto inclua \"e pertence a quem pede\".", "It's **BOLA**, number one in the OWASP API Top 10 2023. Unpredictable ids are an extra layer, not the defence: the defence is that every object lookup includes \"and belongs to the caller\"."),
     [L("O servidor sabia quem estava pedindo?", "Did the server know who was asking?"), L("Ele conferiu se o pedido 4512 era dessa colônia?", "Did it check whether order 4512 belonged to that colony?")]),
   classificar(L("Classifique cada incidente.", "Classify each incident."),
     [("bola", L("BOLA: objeto de outro", "BOLA: someone else's object")), ("bfla", L("BFLA: função sem papel", "BFLA: function without the role"))],
     [(L("Token da Ipê em GET /colonias/atlas/faturas/77", "Ipê token on GET /colonias/atlas/faturas/77"), "bola"),
      (L("Operária chama POST /admin/colonias/ipe/limites", "A worker calls POST /admin/colonias/ipe/limites"), "bfla"),
      (L("Usuário 31 faz PUT /usuarios/32/senha", "User 31 does PUT /usuarios/32/senha"), "bola"),
      (L("Operária baixa GET /relatorios/folha-de-pagamento", "A worker downloads GET /relatorios/folha-de-pagamento"), "bfla"),
      (L("Cliente comum chama DELETE /pedidos/4512 (função de admin)", "A regular customer calls DELETE /pedidos/4512 (an admin function)"), "bfla"),
      (L("Token da Ipê em GET /pedidos?colonia=atlas (listagem)", "Ipê token on GET /pedidos?colonia=atlas (listing)"), "bola")],
     L("BOLA troca o **objeto** (outro id, outra colônia) numa função que a pessoa pode usar. BFLA chama uma **função** que o papel dela não permite, seja qual for o objeto. Listagem também é acesso a objetos: ela filtra pela colônia do token, nunca pelo parâmetro. Muitos vazamentos reais vêm de `?colonia=` ou `?cliente_id=` em listagens e exportações.", "BOLA swaps the **object** (another id, another colony) in a function the person may use. BFLA calls a **function** their role doesn't allow, whatever the object. A listing is object access too: it filters by the token's colony, never by the parameter. Many real leaks come from `?colonia=` or `?cliente_id=` on listings and exports."),
     [L("A pessoa poderia usar essa rota com os próprios dados?", "Could the person use this route with their own data?"), L("Se sim, o problema é o objeto; se não, é a função.", "If yes, the problem is the object; if not, it's the function.")]),
   escolha(L("Na API multi-colônia, de onde vem a colônia usada para filtrar os pedidos?", "In the multi-tenant API, where does the colony used to filter orders come from?"),
     [(L("Do parâmetro da URL, que o gateway já validou como colônia existente", "From the URL parameter, which the gateway already validated as an existing colony"), False,
       L("Validar que a colônia existe não diz que ela é do chamador. É exatamente o ataque do log.", "Validating that the colony exists doesn't say it's the caller's. That's exactly the attack in the log.")),
      (L("Do cabeçalho X-Colonia que o app oficial sempre envia", "From the X-Colonia header the official app always sends"), False,
       L("Qualquer cabeçalho é controlado pelo cliente; o curl manda o valor que quiser.", "Any header is controlled by the client; curl sends whatever value it likes.")),
      (L("Da claim do token; se a URL tem colônia, ela só precisa bater", "From the token's claim; if the URL has a colony, it just has to match"), True,
       L("Isso: a claim é assinada pelo servidor de autorização, o cliente não consegue trocá-la.", "Right: the claim is signed by the authorisation server; the client can't change it."))],
     L("A fonte de verdade sobre \"de qual colônia você é\" é a **credencial verificada**. Tudo que vem no pedido (URL, corpo, cabeçalhos) é entrada do cliente e só pode ser conferido contra o token, nunca usado no lugar dele.", "The source of truth for \"which colony are you from\" is the **verified credential**. Everything in the request (URL, body, headers) is client input and can only be checked against the token, never used instead of it."),
     [L("Qual desses valores o cliente não consegue alterar?", "Which of these values can't the client alter?"), L("Algo assinado pelo servidor.", "Something signed by the server.")]),
   escolha(L("A integração da Ipê só precisa criar pedidos e ler os próprios pedidos. Que escopos o token dela deve ter?", "Ipê's integration only needs to create orders and read its own orders. Which scopes should its token have?"),
     [(L("pedidos:*, para não precisar reemitir no futuro", "pedidos:*, so it doesn't need reissuing later"), False,
       L("Inclui cancelar e excluir. Se o token vazar, vaza tudo isso junto.", "It includes cancelling and deleting. If the token leaks, all of that leaks with it.")),
      (L("pedidos:criar e pedidos:ler", "pedidos:criar and pedidos:ler"), True,
       L("Isso: menor privilégio. Se vazar, o estrago fica limitado ao que a integração já fazia.", "Right: least privilege. If it leaks, the damage is limited to what the integration already did.")),
      (L("admin, porque é parceira antiga e de confiança", "admin, because it's a long-standing, trusted partner"), False,
       L("Confiança na parceira não protege contra token vazado num log ou servidor invadido.", "Trust in the partner doesn't protect against a token leaked in a log or a breached server."))],
     L("**Menor privilégio**: o token carrega só os escopos de que o cliente precisa hoje. Ampliar depois custa uma reemissão; um token amplo demais vazado custa um incidente. Note que escopo limita a função; quais objetos ela alcança continua sendo filtrado pela colônia do token.", "**Least privilege**: the token carries only the scopes the client needs today. Widening later costs a reissue; an over-broad token that leaks costs an incident. Note that scope limits the function; which objects it reaches is still filtered by the token's colony."),
     [L("O que acontece no pior caso, se esse token vazar?", "What happens in the worst case, if this token leaks?"), L("Liste só as ações que a integração realmente faz.", "List only the actions the integration really performs.")]),
   escolha(L("Uma operária da própria Atlas, com escopo pedidos:ler, tenta DELETE /pedidos/4512, que ela vê na lista dela. O que responder?", "A worker from Atlas itself, with scope pedidos:ler, tries DELETE /pedidos/4512, which she can see in her list. What should the answer be?"),
     [(L("404, para não revelar que o pedido existe", "404, so as not to reveal the order exists"), False,
       L("Ela já sabe que existe: acabou de vê-lo. O 404 não esconde nada e ainda confunde o app.", "She already knows it exists: she just saw it. The 404 hides nothing and confuses the app.")),
      (L("401, para ela entrar com outra conta", "401, so she logs in with another account"), False,
       L("Ela está autenticada; 401 faria o app tentar renovar o token à toa.", "She is authenticated; 401 would make the app pointlessly try to refresh the token.")),
      (L("403 com error=\"insufficient_scope\"", "403 with error=\"insufficient_scope\""), True,
       L("Isso: ela vê o objeto, mas não tem a função de excluir.", "Right: she can see the object but lacks the delete function."))],
     L("404 no lugar de 403 serve para **não revelar existência** a quem não deveria saber. Quando a pessoa já enxerga o objeto, esconder não protege nada, e o 403 diz o que falta.", "404 instead of 403 serves to **avoid revealing existence** to someone who shouldn't know. When the person already sees the object, hiding protects nothing, and 403 says what's missing."),
     [L("Ela já sabe que o pedido existe?", "Does she already know the order exists?"), L("Se sim, o que o 404 estaria escondendo?", "If so, what would the 404 be hiding?")]),
   bancada(L("Feche os furos de objeto e de função sem quebrar quem tem direito.", "Close the object and function holes without breaking those who have the right."),
     [("filtro", L("Busca do pedido", "Order lookup"),
       [("id", L("só pelo id", "by id only")), ("param", L("id + colônia da URL", "id + colony from the URL")), ("token", L("id + colônia do token", "id + colony from the token"))]),
      ("alheio", L("Pedido de outra colônia", "Order from another colony"),
       [("403", L("403 Forbidden", "403 Forbidden")), ("404", L("404 Not Found", "404 Not Found"))]),
      ("admin", L("DELETE /pedidos/{id}", "DELETE /pedidos/{id}"),
       [("autenticado", L("qualquer token válido", "any valid token")), ("escopo", L("exige escopo pedidos:admin", "requires scope pedidos:admin"))])],
     {"filtro": "id", "alheio": "403", "admin": "autenticado"},
     [teste(L("Ipê troca a colônia na URL", "Ipê swaps the colony in the URL"), "GET /colonias/atlas/pedidos/4512\nAuthorization: Bearer ...(colonia: ipe)",
        [caso({"filtro": "token", "alheio": "404"}, "404 Not Found", True),
         caso({"filtro": "token"}, L("403 Forbidden · \"este pedido pertence a outra colônia\"", "403 Forbidden · \"this order belongs to another colony\""), False),
         caso({}, L("200 OK · pedido #4512 da Atlas: 12 sementes, entrega na câmara de estoque, galeria 7", "200 OK · Atlas order #4512: 12 seeds, delivery to the stock chamber, gallery 7"), False)]),
      teste(L("Varredura: existe ou não existe?", "Scan: does it exist or not?"), "GET /colonias/ipe/pedidos/4512   (existe, da Atlas)\nGET /colonias/ipe/pedidos/9999   (não existe)\nAuthorization: Bearer ...(colonia: ipe)",
        [caso({"filtro": "id"}, L("200 com o pedido da Atlas / 404 · tudo exposto", "200 with Atlas's order / 404 · everything exposed"), False),
         caso({"filtro": "param"}, L("404 / 404 por acaso: a URL é da Ipê; mas troque a URL para /colonias/atlas e o pedido volta (teste 1)", "404 / 404 by luck: the URL is Ipê's; but switch the URL to /colonias/atlas and the order comes back (test 1)"), True),
         caso({"alheio": "404"}, L("404 / 404 · a Ipê não distingue pedido alheio de pedido inexistente", "404 / 404 · Ipê can't tell another colony's order from a missing one"), True),
         caso({"alheio": "403", "filtro": ["id", "token"]}, L("403 / 404 · a diferença confirma quais ids existem em outra colônia: 1.900 ids mapeados", "403 / 404 · the difference confirms which ids exist in another colony: 1,900 ids mapped"), False),
         caso({}, L("403 / 404 · a diferença confirma quais ids existem em outra colônia: 1.900 ids mapeados", "403 / 404 · the difference confirms which ids exist in another colony: 1,900 ids mapped"), False)]),
      teste(L("Ipê lê o próprio pedido", "Ipê reads its own order"), "GET /colonias/ipe/pedidos/4511\nAuthorization: Bearer ...(colonia: ipe)",
        [caso({}, L("200 OK · pedido #4511 da Ipê", "200 OK · Ipê order #4511"), True)]),
      teste(L("Operária com pedidos:ler tenta excluir", "Worker with pedidos:ler tries to delete"), "DELETE /pedidos/4512\nAuthorization: Bearer ...(colonia: atlas, escopo: pedidos:ler)",
        [caso({"admin": "escopo"}, "403 Forbidden\nWWW-Authenticate: Bearer error=\"insufficient_scope\", scope=\"pedidos:admin\"", True),
         caso({}, L("204 No Content · pedido #4512 excluído por quem só podia ler", "204 No Content · order #4512 deleted by someone who could only read"), False)]),
      teste(L("Gerente da Atlas exclui", "Atlas manager deletes"), "DELETE /pedidos/4513\nAuthorization: Bearer ...(colonia: atlas, escopo: pedidos:admin)",
        [caso({}, "204 No Content", True)])],
     {"filtro": "token", "alheio": "404", "admin": "escopo"},
     L("Filtrar pela colônia **da URL** não adianta: o atacante escolhe a URL. O filtro usa a colônia **do token**, e então um pedido alheio simplesmente não é encontrado: **404**, igual a um id inexistente, sem confirmar nada para quem varre ids. A função de excluir exige **escopo** próprio; quem só lê recebe 403, porque já enxerga o objeto.", "Filtering by the colony **from the URL** doesn't help: the attacker picks the URL. The filter uses the colony **from the token**, and then another colony's order is simply not found: **404**, the same as a missing id, confirming nothing to someone scanning ids. The delete function requires its own **scope**; a reader gets 403, because they can already see the object."),
     [L("Quem controla a URL? E o token?", "Who controls the URL? And the token?"), L("Se 403 e 404 forem diferentes para a Ipê, o que ela aprende varrendo ids?", "If 403 and 404 differ for Ipê, what does it learn by scanning ids?")])],
  escolha(L("A Ipê manda POST /pedidos com o corpo {\"colonia\": \"atlas\", \"item\": \"semente\", \"qtd\": 12} e um token da Ipê. O que o servidor faz com o campo colonia?", "Ipê sends POST /pedidos with the body {\"colonia\": \"atlas\", \"item\": \"semente\", \"qtd\": 12} and an Ipê token. What does the server do with the colonia field?"),
     [(L("Aceita, se a colônia atlas existir no cadastro", "Accepts it, if colony atlas exists in the registry"), False,
       L("A Ipê criaria pedidos em nome da Atlas, cobrados da Atlas.", "Ipê would create orders on Atlas's behalf, billed to Atlas.")),
      (L("Usa a colônia do token; recusa (422) ou ignora o campo", "Uses the token's colony; rejects (422) or ignores the field"), True,
       L("Isso: o dono do recurso novo vem da credencial. Recusar é mais claro para o integrador; ignorar silenciosamente esconde o bug dele.", "Right: the new resource's owner comes from the credential. Rejecting is clearer for the integrator; silently ignoring hides their bug.")),
      (L("Aceita, mas grava um log de auditoria para revisar depois", "Accepts it, but writes an audit log for later review"), False,
       L("O log registra o estrago, não o evita.", "The log records the damage; it doesn't prevent it."))],
     L("Campos que definem dono ou permissão (colonia, papel, dono_id) **não são aceitos do corpo**: o servidor os preenche a partir do token. Aceitar qualquer campo do JSON direto na entidade é o mass assignment, parte de API3:2023 (autorização no nível das propriedades).", "Fields that define ownership or permission (colonia, papel, dono_id) **aren't accepted from the body**: the server fills them in from the token. Copying any JSON field straight into the entity is mass assignment, part of API3:2023 (property-level authorisation)."),
     [L("Quem deveria decidir o dono de um pedido novo?", "Who should decide the owner of a new order?"), L("É o mesmo princípio do filtro de leitura.", "It's the same principle as the read filter.")]),
  L("Cada objeto e cada função se autorizam no servidor, com a colônia vinda do token, nunca do pedido.", "Every object and every function is authorised on the server, with the colony taken from the token, never from the request."),
  [escolha(L("Trocar ids sequenciais por UUID resolve BOLA?", "Does switching sequential ids to UUIDs fix BOLA?"),
     [(L("Resolve, porque ninguém adivinha um UUID", "Yes, because nobody can guess a UUID"), False, L("Ids vazam em links e logs; adivinhar não é o único caminho.", "Ids leak in links and logs; guessing isn't the only way.")),
      (L("Resolve, se o UUID for da versão 4", "Yes, if it's a version 4 UUID"), False, L("A versão não muda o fato de faltar a checagem de dono.", "The version doesn't change the missing owner check.")),
      (L("Não: falta conferir o dono em cada busca", "No: an owner check is missing on every lookup"), True, L("Isso: UUID é camada extra, não a defesa.", "Right: a UUID is an extra layer, not the defence."))],
     L("A defesa contra BOLA é a **checagem de dono** no servidor.", "The defence against BOLA is the **owner check** on the server."),
     [L("O que acontece se o id vazar num e-mail?", "What happens if the id leaks in an email?"), L("O servidor confere o dono?", "Does the server check the owner?")])],
  resumo=L("Uma colônia parceira lê e apaga pedidos de outra trocando ids e chamando rotas de admin.", "A partner colony reads and deletes another colony's orders by swapping ids and calling admin routes.")))

# ---------- Oficina do mundo 5 ----------
_T0S = 1797850800  # relógio padrão da oficina, em segundos
_TOKENS = {
  "tok_ipe_ler": {"sub": "integracao-ipe", "colonia": "ipe", "escopos": ["pedidos:ler"], "exp": _T0S + 900},
  "tok_ipe_edit": {"sub": "painel-ipe", "colonia": "ipe", "escopos": ["pedidos:ler", "pedidos:editar"], "exp": _T0S + 900},
  "tok_atlas_op": {"sub": "operaria-212", "colonia": "atlas", "escopos": ["pedidos:ler"], "exp": _T0S + 900},
  "tok_atlas_ger": {"sub": "gerente-07", "colonia": "atlas", "escopos": ["pedidos:ler", "pedidos:excluir"], "exp": _T0S + 900},
  "tok_admin": {"sub": "ada", "colonia": "atlas", "escopos": ["admin"], "exp": _T0S + 900},
  "tok_vencido": {"sub": "operaria-198", "colonia": "atlas", "escopos": ["pedidos:ler"], "exp": _T0S - 60},
}
_PEDIDOS5 = [
  {"id": "4511", "colonia": "ipe", "item": "semente", "qtd": 12, "status": "aberto"},
  {"id": "4512", "colonia": "atlas", "item": "semente", "qtd": 30, "status": "aberto"},
  {"id": "4513", "colonia": "atlas", "item": "folha", "qtd": 8, "status": "aberto"},
]
_D5 = {"tokens": _TOKENS, "pedidos": _PEDIDOS5}
def _tok(t):
    return {"Authorization": f"Bearer {t}"}
_W_SEM = "Bearer realm=\"atlas\""
_W_INV = "Bearer realm=\"atlas\", error=\"invalid_token\""
def _w_esc(e):
    return f"Bearer realm=\"atlas\", error=\"insufficient_scope\", scope=\"{e}\""

_M05C_INI1 = r'''// GET /pedidos · lista os pedidos de quem chama.
// ctx.dados.tokens simula o validador de JWT: a assinatura, iss e aud já foram conferidos,
// e a tabela guarda as claims { sub, colonia, escopos, exp } (exp em segundos, como no JWT).
function tratar(pedido, ctx) {
  const token = (pedido.cabecalhos.authorization || "").replace("Bearer ", "");
  const claims = ctx.dados.tokens[token];
  if (!claims) return { status: 403, corpo: { erro: "proibido" } }; // TODO: 401 certo, com desafio; e o exp?

  if (pedido.metodo === "GET" && pedido.caminho === "/pedidos") {
    const colonia = pedido.consulta.colonia || claims.colonia; // TODO: de onde vem a colônia?
    return { status: 200, corpo: { itens: ctx.dados.pedidos.filter((p) => p.colonia === colonia) } };
  }
  return { status: 404, corpo: { erro: "rota desconhecida" } };
}

// bearer() → 'Bearer realm="atlas"'   bearer('error="invalid_token"') → 'Bearer realm="atlas", error="invalid_token"'
function bearer(extra) {
  return extra ? `Bearer realm="atlas", ${extra}` : 'Bearer realm="atlas"';
}
'''

_M05C_SOL1 = r'''function tratar(pedido, ctx) {
  const quem = autenticar(pedido, ctx);
  if (quem.erro) return quem.erro;

  if (pedido.metodo === "GET" && pedido.caminho === "/pedidos") {
    // a colônia vem da claim assinada; ?colonia= é ignorado
    return { status: 200, corpo: { itens: ctx.dados.pedidos.filter((p) => p.colonia === quem.colonia) } };
  }
  return { status: 404, corpo: { erro: "rota desconhecida" } };
}

function autenticar(pedido, ctx) {
  const [esquema = "", token] = (pedido.cabecalhos.authorization || "").split(" ");
  if (esquema.toLowerCase() !== "bearer" || !token) return { erro: negar401() };
  const claims = ctx.dados.tokens[token];
  if (!claims || claims.exp * 1000 <= ctx.agora()) return { erro: negar401('error="invalid_token"') };
  return claims;
}

function negar401(extra) {
  return { status: 401, cabecalhos: { "WWW-Authenticate": bearer(extra) }, corpo: { erro: "não autenticado" } };
}

function bearer(extra) {
  return extra ? `Bearer realm="atlas", ${extra}` : 'Bearer realm="atlas"';
}
'''

_M05C_T1 = [
  {"nome": L("Sem token: 401 com desafio, nunca 403", "No token: 401 with a challenge, never 403"), "dados": _D5, "passos": [
    passo(_req("GET", "/pedidos"), {"status": 401, "cabecalhos": {"WWW-Authenticate": _W_SEM}})]},
  {"nome": L("Token desconhecido: invalid_token", "Unknown token: invalid_token"), "dados": _D5, "passos": [
    passo(_req("GET", "/pedidos", _tok("tok_forjado")), {"status": 401, "cabecalhos": {"WWW-Authenticate": _W_INV}})]},
  {"nome": L("O token vence no meio do turno", "The token expires mid-shift"), "dados": _D5, "passos": [
    passo(_req("GET", "/pedidos", _tok("tok_ipe_ler")), {"status": 200}),
    passo(_req("GET", "/pedidos", _tok("tok_ipe_ler")), {"status": 401, "cabecalhos": {"WWW-Authenticate": _W_INV}}, avancar=901),
    passo(_req("GET", "/pedidos", _tok("tok_vencido")), {"status": 401, "cabecalhos": {"WWW-Authenticate": _W_INV}})]},
  {"nome": L("A colônia vem do token, não da URL", "The colony comes from the token, not the URL"), "dados": _D5, "passos": [
    passo(_req("GET", "/pedidos?colonia=atlas", _tok("tok_ipe_ler")), {"status": 200, "campos": {"itens.length": 1, "itens.0.id": "4511"}})]},
  {"nome": L("\"bearer\" minúsculo vale; Basic não", "Lower-case \"bearer\" works; Basic doesn't"), "dados": _D5, "passos": [
    passo(_req("GET", "/pedidos", {"Authorization": "bearer tok_atlas_op"}), {"status": 200, "campos": {"itens.length": 2}}),
    passo(_req("GET", "/pedidos", {"Authorization": "Basic aXBlOnNlbWVudGU="}), {"status": 401, "cabecalhos": {"WWW-Authenticate": _W_SEM}})]},
]

_M05C_INI2 = r'''// Rotas: GET /pedidos, GET /pedidos/{id}, DELETE /pedidos/{id}, GET /admin/colonias.
// A autenticação já está certa. Falta a autorização.
function tratar(pedido, ctx) {
  const quem = autenticar(pedido, ctx);
  if (quem.erro) return quem.erro;
  const m = pedido.caminho.match(/^\/pedidos\/(\w+)$/);

  if (pedido.metodo === "GET" && pedido.caminho === "/pedidos") {
    return { status: 200, corpo: { itens: ctx.dados.pedidos.filter((p) => p.colonia === quem.colonia) } };
  }
  if (pedido.metodo === "GET" && m) {
    const p = ctx.dados.pedidos.find((x) => x.id === m[1]); // TODO
    return p ? { status: 200, corpo: p } : { status: 404, corpo: { erro: "pedido não encontrado" } };
  }
  if (pedido.metodo === "DELETE" && m) {
    ctx.dados.pedidos = ctx.dados.pedidos.filter((x) => x.id !== m[1]); // TODO
    return { status: 204 };
  }
  if (pedido.metodo === "GET" && pedido.caminho === "/admin/colonias") {
    return { status: 200, corpo: { colonias: [...new Set(ctx.dados.pedidos.map((p) => p.colonia))] } }; // TODO
  }
  return { status: 404, corpo: { erro: "rota desconhecida" } };
}

function autenticar(pedido, ctx) {
  const [esquema = "", token] = (pedido.cabecalhos.authorization || "").split(" ");
  if (esquema.toLowerCase() !== "bearer" || !token) return { erro: negar401() };
  const claims = ctx.dados.tokens[token];
  if (!claims || claims.exp * 1000 <= ctx.agora()) return { erro: negar401('error="invalid_token"') };
  return claims;
}
function negar401(extra) {
  return { status: 401, cabecalhos: { "WWW-Authenticate": bearer(extra) }, corpo: { erro: "não autenticado" } };
}
function bearer(extra) {
  return extra ? `Bearer realm="atlas", ${extra}` : 'Bearer realm="atlas"';
}
'''

_M05C_SOL2 = r'''// cada rota declara o escopo que exige: nenhuma fica sem regra por esquecimento
const ROTAS = [
  { metodo: "GET", padrao: /^\/pedidos$/, escopo: "pedidos:ler", acao: listar },
  { metodo: "GET", padrao: /^\/pedidos\/(\w+)$/, escopo: "pedidos:ler", acao: ler },
  { metodo: "DELETE", padrao: /^\/pedidos\/(\w+)$/, escopo: "pedidos:excluir", acao: excluir },
  { metodo: "GET", padrao: /^\/admin\/colonias$/, escopo: "admin", acao: listarColonias },
];
const NAO_ACHEI = { status: 404, corpo: { erro: "pedido não encontrado" } };

function tratar(pedido, ctx) {
  const quem = autenticar(pedido, ctx);
  if (quem.erro) return quem.erro;
  for (const r of ROTAS) {
    const m = pedido.metodo === r.metodo && pedido.caminho.match(r.padrao);
    if (!m) continue;
    if (!quem.escopos.includes(r.escopo)) return negar403(r.escopo);
    return r.acao(ctx, quem, m[1]);
  }
  return { status: 404, corpo: { erro: "rota desconhecida" } };
}

// o objeto só existe para quem é da mesma colônia: alheio e inexistente dão o mesmo 404
function doMeu(ctx, quem, id) {
  return ctx.dados.pedidos.find((p) => p.id === id && p.colonia === quem.colonia);
}
function listar(ctx, quem) {
  return { status: 200, corpo: { itens: ctx.dados.pedidos.filter((p) => p.colonia === quem.colonia) } };
}
function ler(ctx, quem, id) {
  const p = doMeu(ctx, quem, id);
  return p ? { status: 200, corpo: p } : NAO_ACHEI;
}
function excluir(ctx, quem, id) {
  const p = doMeu(ctx, quem, id);
  if (!p) return NAO_ACHEI;
  ctx.dados.pedidos = ctx.dados.pedidos.filter((x) => x !== p);
  return { status: 204 };
}
function listarColonias(ctx) {
  return { status: 200, corpo: { colonias: [...new Set(ctx.dados.pedidos.map((p) => p.colonia))] } };
}

function negar403(escopo) {
  return { status: 403, cabecalhos: { "WWW-Authenticate": bearer(`error="insufficient_scope", scope="${escopo}"`) },
           corpo: { erro: "escopo insuficiente" } };
}
function autenticar(pedido, ctx) {
  const [esquema = "", token] = (pedido.cabecalhos.authorization || "").split(" ");
  if (esquema.toLowerCase() !== "bearer" || !token) return { erro: negar401() };
  const claims = ctx.dados.tokens[token];
  if (!claims || claims.exp * 1000 <= ctx.agora()) return { erro: negar401('error="invalid_token"') };
  return claims;
}
function negar401(extra) {
  return { status: 401, cabecalhos: { "WWW-Authenticate": bearer(extra) }, corpo: { erro: "não autenticado" } };
}
function bearer(extra) {
  return extra ? `Bearer realm="atlas", ${extra}` : 'Bearer realm="atlas"';
}
'''

_M05C_T2 = [
  {"nome": L("Pedido de outra colônia é 404, igual a um que não existe", "Another colony's order is a 404, same as one that doesn't exist"), "dados": _D5, "passos": [
    passo(_req("GET", "/pedidos/4512", _tok("tok_ipe_ler")), {"status": 404, "naoTem": ["item", "colonia", "qtd"]}),
    passo(_req("GET", "/pedidos/9999", _tok("tok_ipe_ler")), {"status": 404})]},
  {"nome": L("A dona lê o próprio pedido", "The owner reads its own order"), "dados": _D5, "passos": [
    passo(_req("GET", "/pedidos/4511", _tok("tok_ipe_ler")), {"status": 200, "campos": {"id": "4511", "qtd": 12}})]},
  {"nome": L("Excluir exige o escopo pedidos:excluir", "Deleting requires the pedidos:excluir scope"), "dados": _D5, "passos": [
    passo(_req("DELETE", "/pedidos/4512", _tok("tok_atlas_op")), {"status": 403, "cabecalhos": {"WWW-Authenticate": _w_esc("pedidos:excluir")}, "dados": {"pedidos.length": 3}})]},
  {"nome": L("A gerente da Atlas não apaga pedido da Ipê", "Atlas's manager can't delete Ipê's order"), "dados": _D5, "passos": [
    passo(_req("DELETE", "/pedidos/4511", _tok("tok_atlas_ger")), {"status": 404, "dados": {"pedidos.length": 3}}),
    passo(_req("DELETE", "/pedidos/4512", _tok("tok_atlas_ger")), {"status": 204, "dados": {"pedidos.length": 2}})]},
  {"nome": L("A rota de administração pede escopo próprio", "The admin route requires its own scope"), "dados": _D5, "passos": [
    passo(_req("GET", "/admin/colonias", _tok("tok_atlas_ger")), {"status": 403, "cabecalhos": {"WWW-Authenticate": _w_esc("admin")}}),
    passo(_req("GET", "/admin/colonias"), {"status": 401}),
    passo(_req("GET", "/admin/colonias", _tok("tok_admin")), {"status": 200, "tem": ["colonias"]})]},
]

_M05C_INI3 = r'''// PATCH /pedidos/{id} · o painel da colônia corrige a quantidade de um pedido.
// autenticar, negar403 e bearer já estão prontos.
function tratar(pedido, ctx) {
  const quem = autenticar(pedido, ctx);
  if (quem.erro) return quem.erro;
  const m = pedido.caminho.match(/^\/pedidos\/(\w+)$/);
  if (pedido.metodo !== "PATCH" || !m) return { status: 404, corpo: { erro: "rota desconhecida" } };

  const alvo = ctx.dados.pedidos.find((p) => p.id === m[1]);
  if (!alvo) return { status: 404, corpo: { erro: "pedido não encontrado" } };
  Object.assign(alvo, pedido.corpo); // TODO: o que o cliente pode mudar? e quem pode?
  return { status: 200, corpo: alvo };
}

function negar403(escopo) {
  return { status: 403, cabecalhos: { "WWW-Authenticate": bearer(`error="insufficient_scope", scope="${escopo}"`) },
           corpo: { erro: "escopo insuficiente" } };
}
function autenticar(pedido, ctx) {
  const [esquema = "", token] = (pedido.cabecalhos.authorization || "").split(" ");
  if (esquema.toLowerCase() !== "bearer" || !token) return { erro: negar401() };
  const claims = ctx.dados.tokens[token];
  if (!claims || claims.exp * 1000 <= ctx.agora()) return { erro: negar401('error="invalid_token"') };
  return claims;
}
function negar401(extra) {
  return { status: 401, cabecalhos: { "WWW-Authenticate": bearer(extra) }, corpo: { erro: "não autenticado" } };
}
function bearer(extra) {
  return extra ? `Bearer realm="atlas", ${extra}` : 'Bearer realm="atlas"';
}
'''

_M05C_SOL3 = r'''const EDITAVEIS = ["qtd"]; // lista do que pode entrar, não do que é proibido

function tratar(pedido, ctx) {
  const quem = autenticar(pedido, ctx);
  if (quem.erro) return quem.erro;
  const m = pedido.caminho.match(/^\/pedidos\/(\w+)$/);
  if (pedido.metodo !== "PATCH" || !m) return { status: 404, corpo: { erro: "rota desconhecida" } };
  if (!quem.escopos.includes("pedidos:editar")) return negar403("pedidos:editar");

  const alvo = ctx.dados.pedidos.find((p) => p.id === m[1] && p.colonia === quem.colonia);
  if (!alvo) return { status: 404, corpo: { erro: "pedido não encontrado" } };

  const corpo = pedido.corpo;
  if (!corpo || typeof corpo !== "object") return { status: 422, corpo: { erro: "envie um objeto JSON" } };
  const recusados = Object.keys(corpo).filter((k) => !EDITAVEIS.includes(k));
  if (recusados.length) return { status: 422, corpo: { erro: "campos que o cliente não pode alterar", campos: recusados } };
  if (!Number.isInteger(corpo.qtd) || corpo.qtd <= 0) return { status: 422, corpo: { erro: "qtd precisa ser um inteiro positivo" } };

  alvo.qtd = corpo.qtd;
  return { status: 200, corpo: alvo };
}

function negar403(escopo) {
  return { status: 403, cabecalhos: { "WWW-Authenticate": bearer(`error="insufficient_scope", scope="${escopo}"`) },
           corpo: { erro: "escopo insuficiente" } };
}
function autenticar(pedido, ctx) {
  const [esquema = "", token] = (pedido.cabecalhos.authorization || "").split(" ");
  if (esquema.toLowerCase() !== "bearer" || !token) return { erro: negar401() };
  const claims = ctx.dados.tokens[token];
  if (!claims || claims.exp * 1000 <= ctx.agora()) return { erro: negar401('error="invalid_token"') };
  return claims;
}
function negar401(extra) {
  return { status: 401, cabecalhos: { "WWW-Authenticate": bearer(extra) }, corpo: { erro: "não autenticado" } };
}
function bearer(extra) {
  return extra ? `Bearer realm="atlas", ${extra}` : 'Bearer realm="atlas"';
}
'''

def _patch(id, corpo, tok="tok_ipe_edit"):
    return _req("PATCH", f"/pedidos/{id}", _tok(tok), corpo)

_M05C_T3 = [
  {"nome": L("Edita a quantidade do próprio pedido", "Edits the quantity of its own order"), "dados": _D5, "passos": [
    passo(_patch("4511", {"qtd": 20}), {"status": 200, "campos": {"qtd": 20}, "dados": {"pedidos.0.qtd": 20}})]},
  {"nome": L("A colônia não muda pelo corpo", "The colony can't be changed through the body"), "dados": _D5, "passos": [
    passo(_patch("4511", {"qtd": 20, "colonia": "atlas"}), {"status": 422, "dados": {"pedidos.0.colonia": "ipe", "pedidos.0.qtd": 12}})]},
  {"nome": L("Ninguém aprova o próprio pedido", "Nobody approves their own order"), "dados": _D5, "passos": [
    passo(_patch("4511", {"status": "aprovado"}), {"status": 422, "dados": {"pedidos.0.status": "aberto"}})]},
  {"nome": L("Pedido de outra colônia: 404", "Another colony's order: 404"), "dados": _D5, "passos": [
    passo(_patch("4512", {"qtd": 1}), {"status": 404, "dados": {"pedidos.1.qtd": 30}})]},
  {"nome": L("Sem pedidos:editar: 403 com o escopo que falta", "Without pedidos:editar: 403 naming the missing scope"), "dados": _D5, "passos": [
    passo(_patch("4511", {"qtd": 20}, "tok_ipe_ler"), {"status": 403, "cabecalhos": {"WWW-Authenticate": _w_esc("pedidos:editar")}, "dados": {"pedidos.0.qtd": 12}})]},
]

M.append(missao("m05c", 5, L("Oficina: a portaria escrita à mão", "Workshop: the gate written by hand"), "tico",
  L("Segunda, 08h15. O Tico passou o fim de semana escrevendo o middleware de autorização e está orgulhoso: \"Funciona com o meu token!\" A Ruth roda os incidentes dos últimos meses contra o código dele: GET /pedidos sem token devolve 403 e o app do turno desloga todo mundo; ?colonia=atlas na URL entrega os pedidos da Atlas para a Ipê; DELETE /pedidos/4511 apaga pedido de outra colônia; e GET /admin/colonias abre para qualquer token válido. \"Agora você conserta, e cada conserto vira teste.\"",
    "Monday, 08:15. Tico spent the weekend writing the authorisation middleware and is proud of it: \"It works with my token!\" Ruth runs the last few months' incidents against his code: GET /pedidos without a token returns 403 and the shift app logs everyone out; ?colonia=atlas in the URL hands Atlas's orders to Ipê; DELETE /pedidos/4511 deletes another colony's order; and GET /admin/colonias is open to any valid token. \"Now you fix it, and every fix becomes a test.\""),
  L("A portaria tem três perguntas, nesta ordem. **Quem é você?** Sem credencial Bearer, 401 com `WWW-Authenticate: Bearer realm=\"atlas\"`; credencial inválida ou vencida, o mesmo com `error=\"invalid_token\"` (RFC 6750). **Esta função é para você?** Cada rota declara o escopo que exige; faltou, 403 com `error=\"insufficient_scope\"` e o `scope` necessário (contra BFLA). **Este objeto é seu?** A busca já filtra pela colônia da claim; objeto alheio e inexistente dão o mesmo 404 (contra BOLA). E na escrita, o cliente só muda o que está numa **lista de campos permitidos** (contra mass assignment, API3:2023). O nome do esquema de autenticação não diferencia maiúsculas (RFC 9110): \"bearer\" vale.",
    "The gate asks three questions, in this order. **Who are you?** No Bearer credential: 401 with `WWW-Authenticate: Bearer realm=\"atlas\"`; an invalid or expired credential: the same with `error=\"invalid_token\"` (RFC 6750). **Is this function for you?** Each route declares the scope it requires; if it's missing, 403 with `error=\"insufficient_scope\"` and the required `scope` (against BFLA). **Is this object yours?** The lookup already filters by the claim's colony; someone else's object and a non-existent one give the same 404 (against BOLA). And on writes, the client can only change what's on an **allow-list of fields** (against mass assignment, API3:2023). The authentication scheme name is case-insensitive (RFC 9110): \"bearer\" works."),
  [termo(L("Desafio (WWW-Authenticate)", "Challenge (WWW-Authenticate)"), L("O cabeçalho do 401 que diz o esquema esperado e, se houver, o erro do token.", "The 401 header that states the expected scheme and, if any, the token error.")),
   termo(L("insufficient_scope", "insufficient_scope"), L("Erro do RFC 6750 para token válido sem o escopo da rota; vai num 403 com o scope que falta.", "RFC 6750 error for a valid token lacking the route's scope; sent in a 403 with the missing scope.")),
   termo(L("Lista de campos permitidos", "Field allow-list"), L("Os únicos campos do corpo que o cliente pode alterar; qualquer outro é recusado.", "The only body fields the client may change; anything else is rejected."))],
  [oficina(L("Conserte a autenticação de GET /pedidos. Sem Authorization com esquema Bearer (sem diferenciar maiúsculas): 401 com WWW-Authenticate: Bearer realm=\"atlas\". Token que não está na tabela ou com exp vencido (exp em segundos, ctx.agora() em ms): 401 com error=\"invalid_token\". A lista mostra só os pedidos da colônia do token, seja qual for o ?colonia= da URL.",
       "Fix authentication on GET /pedidos. No Authorization with the Bearer scheme (case-insensitive): 401 with WWW-Authenticate: Bearer realm=\"atlas\". A token not in the table or with an expired exp (exp in seconds, ctx.agora() in ms): 401 with error=\"invalid_token\". The list shows only the token colony's orders, whatever ?colonia= the URL carries."),
     _M05C_INI1, _M05C_T1, _M05C_SOL1,
     L("O 401 com desafio diz ao app \"autentique de novo\"; o 403 diria \"não adianta\", e é por isso que o app do turno deslogava todo mundo. O exp do JWT está em segundos e o relógio em milissegundos: comparar direto faz todo token parecer válido para sempre. E a colônia do filtro vem da claim, que o cliente não consegue alterar.",
       "A 401 with a challenge tells the app \"authenticate again\"; a 403 would say \"don't bother\", which is why the shift app logged everyone out. The JWT exp is in seconds and the clock in milliseconds: comparing them directly makes every token look valid forever. And the filter's colony comes from the claim, which the client can't alter."),
     [L("O que separa \"não mandou credencial\" de \"mandou uma credencial ruim\" no cabeçalho de resposta?", "What separates \"sent no credential\" from \"sent a bad credential\" in the response header?"),
      L("const [esquema = \"\", token] = (pedido.cabecalhos.authorization || \"\").split(\" \"); if (esquema.toLowerCase() !== \"bearer\" || !token) ...; if (claims.exp * 1000 <= ctx.agora()) ...", "const [esquema = \"\", token] = (pedido.cabecalhos.authorization || \"\").split(\" \"); if (esquema.toLowerCase() !== \"bearer\" || !token) ...; if (claims.exp * 1000 <= ctx.agora()) ...")],
     contexto=tabela([L("Token", "Token"), L("Colônia", "Colony"), L("Escopos", "Scopes"), L("exp", "exp")],
       [["tok_ipe_ler", "ipe", "pedidos:ler", L("daqui a 15 min", "in 15 min")],
        ["tok_atlas_op", "atlas", "pedidos:ler", L("daqui a 15 min", "in 15 min")],
        ["tok_atlas_ger", "atlas", "pedidos:ler, pedidos:excluir", L("daqui a 15 min", "in 15 min")],
        ["tok_admin", "atlas", "admin", L("daqui a 15 min", "in 15 min")],
        ["tok_vencido", "atlas", "pedidos:ler", L("venceu há 1 min", "expired 1 min ago")]],
       L("O que ctx.dados.tokens guarda (claims já conferidas)", "What ctx.dados.tokens holds (claims already verified)"))),
   oficina(L("Agora a autorização das quatro rotas. GET /pedidos e GET /pedidos/{id} exigem pedidos:ler; DELETE /pedidos/{id} exige pedidos:excluir; GET /admin/colonias exige admin. Faltou o escopo: 403 com WWW-Authenticate: Bearer realm=\"atlas\", error=\"insufficient_scope\", scope=\"<escopo da rota>\". Pedido de outra colônia ou inexistente: 404, sem nenhum dado do pedido. Exclusão bem-sucedida: 204.",
       "Now authorisation for the four routes. GET /pedidos and GET /pedidos/{id} require pedidos:ler; DELETE /pedidos/{id} requires pedidos:excluir; GET /admin/colonias requires admin. Missing scope: 403 with WWW-Authenticate: Bearer realm=\"atlas\", error=\"insufficient_scope\", scope=\"<the route's scope>\". Another colony's order or a non-existent one: 404, with no order data. Successful deletion: 204."),
     _M05C_INI2, _M05C_T2, _M05C_SOL2,
     L("Uma tabela de rotas com o escopo de cada uma faz a regra ser **declarada**, não lembrada: rota nova sem escopo salta aos olhos na revisão. O escopo vem antes do objeto, então o 403 sai igual para qualquer id. A busca filtra por id **e** colônia num passo só: não existe um momento em que o código tem o pedido alheio na mão e precisa lembrar de recusar.",
       "A route table with each route's scope makes the rule **declared**, not remembered: a new route without a scope stands out in review. Scope comes before the object, so the 403 is the same for any id. The lookup filters by id **and** colony in a single step: there's no moment when the code holds someone else's order and has to remember to refuse it."),
     [L("O que muda entre a gerente da Atlas apagar 4512 e apagar 4511?", "What changes between Atlas's manager deleting 4512 and deleting 4511?"),
      L("const ROTAS = [{ metodo: \"DELETE\", padrao: /^\\/pedidos\\/(\\w+)$/, escopo: \"pedidos:excluir\", acao: excluir }, ...]; e find((p) => p.id === id && p.colonia === quem.colonia)", "const ROTAS = [{ metodo: \"DELETE\", padrao: /^\\/pedidos\\/(\\w+)$/, escopo: \"pedidos:excluir\", acao: excluir }, ...]; and find((p) => p.id === id && p.colonia === quem.colonia)")]),
   escolha(L("Com o seu código, tok_ipe_ler recebe 403 em DELETE /pedidos/4511 (dela) e também em DELETE /pedidos/4512 (da Atlas). Alguém da auditoria diz que o 403 vaza a existência do 4512. Tem razão?", "With your code, tok_ipe_ler gets 403 on DELETE /pedidos/4511 (its own) and also on DELETE /pedidos/4512 (Atlas's). Someone from audit says the 403 leaks that 4512 exists. Are they right?"),
     [(L("Sim; troque por 401 para o cliente renovar o token", "Yes; switch to 401 so the client renews the token"), False,
       L("Renovar devolve um token com os mesmos escopos, e o app entra em laço de login, o incidente do m05a.", "Renewing returns a token with the same scopes, and the app loops through login, the m05a incident.")),
      (L("Não: o escopo é conferido antes do objeto, e o 403 sai igual para qualquer id", "No: scope is checked before the object, and the 403 is the same for any id"), True,
       L("Isso: até o id 9999 dá 403. A resposta não depende do objeto, então não diz nada sobre ele.", "Right: even id 9999 gives 403. The response doesn't depend on the object, so it says nothing about it.")),
      (L("Sim; o certo é 404 para tudo, inclusive para falta de escopo", "Yes; the right answer is 404 for everything, including missing scope"), False,
       L("O cliente perde a informação de qual escopo pedir, e o RFC 6750 define insufficient_scope num 403.", "The client loses the information about which scope to request, and RFC 6750 defines insufficient_scope in a 403."))],
     L("Uma resposta só vaza a existência de um objeto se **muda conforme o objeto**. Conferir o escopo antes de buscar o objeto faz o 403 ser o mesmo para qualquer id. O 404 fica para quem tem o escopo e pede o que não é seu.", "A response only leaks an object's existence if it **changes depending on the object**. Checking scope before looking up the object makes the 403 identical for any id. The 404 is for those who have the scope and ask for what isn't theirs."),
     [L("Teste mentalmente DELETE /pedidos/9999 com o mesmo token.", "Mentally try DELETE /pedidos/9999 with the same token."),
      L("Se a resposta é igual para um id que existe e um que não existe, ela revela alguma coisa?", "If the response is the same for an id that exists and one that doesn't, does it reveal anything?")])],
  oficina(L("Caso novo: PATCH /pedidos/{id}, para o painel corrigir a quantidade. Exige o escopo pedidos:editar (403 com insufficient_scope, como antes). Pedido de outra colônia: 404. O cliente só pode alterar qtd (inteiro positivo); qualquer outro campo no corpo (colonia, status, preco...) faz o pedido inteiro ser recusado com 422, sem gravar nada. Sucesso: 200 com o pedido.",
       "New case: PATCH /pedidos/{id}, for the dashboard to correct the quantity. Requires the pedidos:editar scope (403 with insufficient_scope, as before). Another colony's order: 404. The client may only change qtd (positive integer); any other field in the body (colonia, status, preco...) makes the whole request be rejected with 422, writing nothing. Success: 200 with the order."),
     _M05C_INI3, _M05C_T3, _M05C_SOL3,
     L("Object.assign(alvo, corpo) é o mass assignment em uma linha: qualquer campo que o cliente inventar vira dado. A defesa é uma **lista do que entra**, não uma lista do que é proibido (essa sempre esquece o campo novo). Recusar com 422 em vez de ignorar em silêncio avisa o cliente de que ele tentou algo que não vale.",
       "Object.assign(alvo, corpo) is mass assignment in one line: any field the client invents becomes data. The defence is a **list of what's allowed in**, not a list of what's forbidden (that one always misses the new field). Rejecting with 422 rather than silently ignoring tells the client it tried something that doesn't count."),
     [L("Quais chaves do corpo o cliente tem direito de mandar?", "Which body keys is the client entitled to send?"),
      L("const recusados = Object.keys(corpo).filter((k) => !EDITAVEIS.includes(k)); if (recusados.length) return { status: 422, ... }", "const recusados = Object.keys(corpo).filter((k) => !EDITAVEIS.includes(k)); if (recusados.length) return { status: 422, ... }")]),
  L("Na portaria, nesta ordem: quem é (401 com desafio), se a função é sua (403 com o escopo), se o objeto é seu (404); e na escrita, só os campos da lista.", "At the gate, in this order: who you are (401 with a challenge), whether the function is yours (403 with the scope), whether the object is yours (404); and on writes, only the listed fields."),
  [escolha(L("Um JWT tem exp = 1797851700. ctx.agora() devolve 1797851800000. O token vale?", "A JWT has exp = 1797851700. ctx.agora() returns 1797851800000. Is the token valid?"),
     [(L("Vale: 1797851700 é menor que 1797851800000", "Yes: 1797851700 is smaller than 1797851800000"), False, L("Esse é o bug: comparou segundos com milissegundos e o token nunca vence.", "That's the bug: it compared seconds with milliseconds and the token never expires.")),
      (L("Venceu há 100 s", "It expired 100 s ago"), True, L("Isso: 1797851700 × 1000 = 1797851700000, 100.000 ms antes de agora.", "Right: 1797851700 × 1000 = 1797851700000, 100,000 ms before now.")),
      (L("Não dá para saber sem consultar o servidor de identidade", "You can't tell without asking the identity server"), False, L("O exp está no próprio token assinado; basta converter a unidade.", "The exp is in the signed token itself; you just convert the unit."))],
     L("exp do JWT é em segundos (NumericDate); converta antes de comparar.", "The JWT exp is in seconds (NumericDate); convert before comparing."),
     [L("Em que unidade está cada número?", "What unit is each number in?"), L("Multiplique o exp por 1000.", "Multiply exp by 1000.")]),
   escolha(L("PATCH /pedidos/4511 chega com {\"qtd\": 20, \"status\": \"aprovado\"}. O que a portaria faz?", "PATCH /pedidos/4511 arrives with {\"qtd\": 20, \"status\": \"aprovado\"}. What does the gate do?"),
     [(L("Grava qtd e ignora status em silêncio", "Saves qtd and silently ignores status"), False, L("Gravar só metade engana o cliente, que acha que o pedido foi aprovado.", "Saving only half misleads the client, who thinks the order was approved.")),
      (L("Grava os dois, porque o token tem pedidos:editar", "Saves both, because the token has pedidos:editar")
       , False, L("Escopo de editar não dá direito a todos os campos: status é do servidor.", "An edit scope doesn't grant every field: status belongs to the server.")),
      (L("Recusa tudo com 422, apontando o campo status", "Rejects everything with 422, naming the status field"), True, L("Isso: nada é gravado e o cliente sabe qual campo não pode mandar.", "Right: nothing is saved and the client knows which field it can't send."))],
     L("Campo fora da lista permitida recusa o pedido inteiro.", "A field outside the allow-list rejects the whole request."),
     [L("status está na lista do que o cliente pode mudar?", "Is status on the list of what the client may change?"), L("Gravar metade é melhor ou pior do que recusar tudo?", "Is saving half better or worse than rejecting everything?")])],
  resumo=L("Escrever a autenticação e a autorização por função, por objeto e por campo que o Tico deixou abertas.", "Writing the authentication and the function-, object- and field-level authorisation Tico left open."),
  oficina=True))

# ======================= Mundo 6 · Architecture =======================
M.append(missao("m06a", 6, L("O handler que sabia demais", "The handler that knew too much"), "tico",
  L("O handler de POST /pedidos tem 340 linhas: lê o JSON, confere o estoque, calcula o desconto de parceiro, grava no jardim de fungo, manda e-mail e devolve o objeto do banco inteiro. Agora a fila de reposição precisa criar pedidos sem passar por HTTP, e o Tico copiou 200 dessas linhas para o worker. Na semana passada, GET /pedidos/4512 devolveu custo_interno e o hash de senha da operária responsável, que veio junto pelo relacionamento.",
    "The POST /pedidos handler is 340 lines long: it reads the JSON, checks stock, works out the partner discount, writes to the fungus garden, sends an email and returns the whole database object. Now the restocking queue needs to create orders without going through HTTP, and Tico copied 200 of those lines into the worker. Last week, GET /pedidos/4512 returned custo_interno and the responsible worker's password hash, which came along through the relationship."),
  L("Separe três papéis. O **handler** (controller) traduz HTTP: valida o **formato** na borda (tipos, campos obrigatórios), chama o caso de uso e converte o resultado em resposta. O **serviço de domínio** (caso de uso) guarda a **regra de negócio** e não sabe o que é HTTP, então funciona igual chamado por uma rota, um worker ou um script. O **repositório** esconde como os dados são guardados. Erros de domínio (EstoqueInsuficiente, PedidoJaFaturado) viram status HTTP num **único mapa** na borda, em problem details (RFC 9457). E a resposta tem formato próprio (um DTO), nunca a entidade do banco serializada: campo novo na tabela não pode virar campo novo na API sem ninguém decidir (OWASP API3:2023).",
    "Split three roles. The **handler** (controller) translates HTTP: it validates the **format** at the edge (types, required fields), calls the use case and turns the result into a response. The **domain service** (use case) holds the **business rule** and knows nothing about HTTP, so it behaves the same whether called by a route, a worker or a script. The **repository** hides how data is stored. Domain errors (EstoqueInsuficiente, PedidoJaFaturado) become HTTP statuses in a **single map** at the edge, as problem details (RFC 9457). And the response has its own shape (a DTO), never the serialised database entity: a new table column must not become a new API field without anyone deciding so (OWASP API3:2023)."),
  [termo(L("Handler / controller", "Handler / controller"), L("A camada que fala HTTP: lê o pedido, valida o formato, chama o caso de uso, monta a resposta.", "The layer that speaks HTTP: reads the request, validates the format, calls the use case, builds the response.")),
   termo(L("Serviço de domínio", "Domain service"), L("Onde mora a regra de negócio, sem saber de HTTP nem de banco.", "Where the business rule lives, knowing nothing about HTTP or the database.")),
   termo(L("Repositório", "Repository"), L("Interface para buscar e guardar entidades, escondendo o armazenamento.", "An interface for fetching and storing entities, hiding the storage.")),
   termo(L("DTO de resposta", "Response DTO"), L("O formato explícito que a API devolve, separado da entidade do banco.", "The explicit shape the API returns, separate from the database entity."))],
  [classificar(L("Onde cada responsabilidade deve morar?", "Where should each responsibility live?"),
     [("handler", L("Handler (borda HTTP)", "Handler (HTTP edge)")), ("dominio", L("Serviço de domínio", "Domain service")), ("repo", L("Repositório", "Repository"))],
     [(L("Conferir que qtd é inteiro e que o campo item veio", "Check that qtd is an integer and that item is present"), "handler"),
      (L("Recusar o pedido se o estoque não cobre a quantidade", "Reject the order if stock doesn't cover the quantity"), "dominio"),
      (L("Dar 10% de desconto a parceiros acima de 100 sementes", "Give partners a 10% discount above 100 seeds"), "dominio"),
      (L("Converter EstoqueInsuficiente em 409 com problem details", "Turn EstoqueInsuficiente into a 409 with problem details"), "handler"),
      (L("Buscar pedido por id e colônia no jardim de fungo", "Fetch an order by id and colony from the fungus garden"), "repo"),
      (L("Ler o cabeçalho Idempotency-Key", "Read the Idempotency-Key header"), "handler")],
     L("Tudo que depende de HTTP (cabeçalhos, status, formato do JSON) fica no handler. Tudo que valeria igual se o pedido viesse da fila (estoque, desconto) é domínio. Como e onde os dados estão guardados é do repositório.", "Everything that depends on HTTP (headers, statuses, JSON shape) stays in the handler. Everything that would hold just the same if the order came from the queue (stock, discount) is domain. How and where data is stored belongs to the repository."),
     [L("Essa regra continuaria valendo se o pedido viesse da fila de reposição?", "Would this rule still apply if the order came from the restocking queue?"), L("Cabeçalho e status só existem em HTTP.", "Headers and statuses only exist in HTTP.")]),
   escolha(L("Dois pedidos chegam: {\"qtd\": \"doze\"} e {\"qtd\": 500} com estoque 40. Onde cada um deve ser barrado?", "Two requests arrive: {\"qtd\": \"doze\"} and {\"qtd\": 500} with stock at 40. Where should each be stopped?"),
     [(L("Os dois no handler, que já consulta o estoque pelo repositório", "Both in the handler, which already queries stock through the repository"), False,
       L("A regra de estoque vira código HTTP; o worker da fila não passa pelo handler e cria pedidos sem estoque.", "The stock rule becomes HTTP code; the queue worker doesn't go through the handler and creates orders without stock.")),
      (L("\"doze\" na borda, como formato; 500 no domínio, como regra", "\"doze\" at the edge, as format; 500 in the domain, as a rule"), True,
       L("Isso: \"doze\" nem é um número, o domínio nem deveria recebê-lo. 500 é um número válido que esbarra numa regra de negócio.", "Right: \"doze\" isn't even a number, so the domain shouldn't receive it. 500 is a valid number that runs into a business rule.")),
      (L("Os dois no domínio, para ter toda validação num lugar só", "Both in the domain, to keep all validation in one place"), False,
       L("O domínio passaria a receber texto cru e a conhecer JSON; cada chamador teria de mandar dados não convertidos.", "The domain would start receiving raw text and knowing about JSON; every caller would have to send unconverted data."))],
     L("**Formato** (tipo, obrigatório, tamanho) se confere na borda, antes de chamar o domínio. **Regra** (estoque, limite de crédito, estado do pedido) mora no domínio. Muitas APIs respondem formato com 400 ou 422 e regra com 409 ou 422; escolha uma convenção e documente, mas não misture os lugares.", "**Format** (type, required, length) is checked at the edge, before calling the domain. **Rules** (stock, credit limit, order state) live in the domain. Many APIs answer format errors with 400 or 422 and rule errors with 409 or 422; pick a convention and document it, but don't mix up the places."),
     [L("Para saber se 500 é demais, é preciso consultar o quê?", "To know whether 500 is too many, what do you need to consult?"), L("\"doze\" precisa de algum dado do negócio para ser recusado?", "Does \"doze\" need any business data to be rejected?")]),
   escolha(L("O Tico fez o serviço de domínio levantar HTTPException(409) quando falta estoque. Qual é o problema?", "Tico made the domain service raise HTTPException(409) when stock runs out. What's the problem?"),
     [(L("409 está errado; o certo seria 400 Bad Request", "409 is wrong; it should be 400 Bad Request"), False,
       L("O código é discutível, mas trocar o número deixa o domínio tão preso ao HTTP quanto antes.", "The code is debatable, but changing the number leaves the domain just as tied to HTTP.")),
      (L("O domínio depende de HTTP; o worker recebe 409", "The domain depends on HTTP; the worker gets a 409"), True,
       L("Isso: um job da fila não tem a quem devolver 409. O domínio levanta EstoqueInsuficiente e cada borda traduz.", "Right: a queue job has nobody to return a 409 to. The domain raises EstoqueInsuficiente and each edge translates it.")),
      (L("Exceções são lentas; o domínio deveria devolver None", "Exceptions are slow; the domain should return None")
       , False, L("Desempenho não é a questão, e None esconde o motivo da recusa.", "Performance isn't the issue, and None hides the reason for refusing."))],
     L("O domínio fala a língua do negócio: **EstoqueInsuficiente(disponivel=40, pedido=500)**. A borda HTTP traduz para 409 + problem details; o worker traduz para \"mover para revisão\"; um script de linha de comando, para uma mensagem. Uma regra, várias bordas.", "The domain speaks the business's language: **EstoqueInsuficiente(disponivel=40, pedido=500)**. The HTTP edge translates it into 409 + problem details; the worker into \"move to review\"; a command-line script into a message. One rule, many edges."),
     [L("Quem mais chama esse serviço além da rota HTTP?", "Who else calls this service besides the HTTP route?"), L("O que um worker faria com um status HTTP?", "What would a worker do with an HTTP status?")]),
   multipla(L("Marque os campos que não deveriam sair na resposta pública de GET /pedidos/4512.", "Tick the fields that shouldn't appear in the public response of GET /pedidos/4512."),
     [(L("custo_interno", "custo_interno"), True),
      (L("operaria.senha_hash", "operaria.senha_hash"), True),
      (L("margem_parceiro", "margem_parceiro"), True),
      (L("status", "status"), False),
      (L("itens", "itens"), False),
      (L("criado_em", "criado_em"), False)],
     L("Custo, margem e hash de senha são dados internos que vazaram porque a entidade inteira foi serializada, inclusive o relacionamento com a operária. Com um **DTO de resposta**, cada campo público é uma decisão explícita, e coluna nova no banco não aparece sozinha na API.", "Cost, margin and password hash are internal data that leaked because the whole entity was serialised, including the relationship with the worker. With a **response DTO**, every public field is an explicit decision, and a new database column doesn't show up in the API on its own."),
     [L("O que a Colônia Ipê precisa saber sobre o próprio pedido?", "What does Colônia Ipê need to know about its own order?"), L("Desconfie de tudo que é custo, margem ou credencial.", "Be suspicious of anything about cost, margin or credentials.")],
     contexto=troca(L("Resposta atual", "Current response"), "GET /pedidos/4512\n\n200 OK\n{\"id\": 4512, \"status\": \"separado\", \"criado_em\": \"2026-12-18T18:02:11Z\",\n \"itens\": [{\"item\": \"semente\", \"qtd\": 12}],\n \"custo_interno\": 3.10, \"margem_parceiro\": 0.42,\n \"operaria\": {\"id\": 31, \"nome\": \"Lia\", \"senha_hash\": \"$2b$12$Qe...\"}}")),
   escolha(L("EstoqueInsuficiente vira 409 em POST /pedidos e 500 em PUT /pedidos/{id}/itens, porque quem escreveu o PUT esqueceu o try/except. Como evitar que isso se repita?", "EstoqueInsuficiente becomes 409 on POST /pedidos and 500 on PUT /pedidos/{id}/itens, because whoever wrote the PUT forgot the try/except. How do you stop this happening again?"),
     [(L("Um mapa central erro → status para todas as rotas", "One central error → status map for all routes"), True,
       L("Isso: um tratador de exceções na borda traduz cada erro de domínio para status e type do problem details, igual em todas as rotas.", "Right: one exception handler at the edge translates each domain error into a status and problem details type, the same on every route.")),
      (L("Um checklist na revisão para lembrar do try/except", "A review checklist to remember the try/except"), False,
       L("Depende de memória humana a cada rota nova; foi exatamente o que falhou.", "It relies on human memory for every new route; that's exactly what failed.")),
      (L("O domínio devolver o número do status junto do erro", "The domain returning the status number along with the error"), False,
       L("Põe HTTP de volta no domínio e cada rota ainda precisa lembrar de usar o número.", "It puts HTTP back into the domain and every route still has to remember to use the number."))],
     L("Um **único lugar** decide como EstoqueInsuficiente, PedidoJaFaturado ou ColoniaBloqueada viram HTTP. Erro de domínio sem mapeamento cai num 500 genérico e é logado, para alguém mapeá-lo. Assim a API responde igual em todas as rotas, com o mesmo type.", "A **single place** decides how EstoqueInsuficiente, PedidoJaFaturado or ColoniaBloqueada become HTTP. An unmapped domain error falls back to a generic 500 and is logged so someone maps it. That way the API answers the same on every route, with the same type."),
     [L("O que garantiria a mesma resposta numa rota que ainda nem foi escrita?", "What would guarantee the same response on a route that hasn't even been written yet?"), L("Pense num tratador registrado uma vez no framework.", "Think of a handler registered once in the framework.")]),
   bancada(L("Reorganize o serviço de pedidos para que HTTP, fila e respostas se comportem bem.", "Reorganise the orders service so HTTP, the queue and responses all behave."),
     [("validacao", L("Validação", "Validation"),
       [("nenhuma", L("nenhuma: confia no cliente", "none: trust the client")),
        ("borda_dominio", L("formato na borda, regra no domínio", "format at the edge, rule in the domain")),
        ("handler_tudo", L("formato e regra de estoque no handler", "format and stock rule in the handler"))]),
      ("erros", L("Erros de domínio", "Domain errors"),
       [("cada", L("cada handler trata do seu jeito", "each handler deals with them its own way")),
        ("mapa", L("mapa central erro → status", "central map error → status")),
        ("http", L("o domínio levanta HTTPException", "the domain raises HTTPException"))]),
      ("resposta", L("Resposta", "Response"),
       [("entidade", L("serializar a entidade do banco", "serialise the database entity")), ("dto", L("DTO de resposta explícito", "explicit response DTO"))])],
     {"validacao": "nenhuma", "erros": "cada", "resposta": "entidade"},
     [teste(L("Formato inválido", "Invalid format"), "POST /pedidos\n{\"item\":\"semente\",\"qtd\":\"doze\"}",
        [caso({"validacao": "nenhuma"}, "500 Internal Server Error\nTypeError: '<' not supported between instances of 'str' and 'int'\n  servico_pedidos.py:41", False),
         caso({}, L("422 Unprocessable Content · application/problem+json\n{\"type\": \"/erros/formato\", \"errors\": [{\"pointer\": \"#/qtd\", \"detail\": \"deve ser inteiro\"}]}", "422 Unprocessable Content · application/problem+json\n{\"type\": \"/erros/formato\", \"errors\": [{\"pointer\": \"#/qtd\", \"detail\": \"must be an integer\"}]}"), True)]),
      teste(L("Fila de reposição cria pedido (sem HTTP)", "Restocking queue creates an order (no HTTP)"), "worker: CriarPedido(item=\"semente\", qtd=500)\n(estoque: 40)",
        [caso({"validacao": ["nenhuma", "handler_tudo"]}, L("pedido #4520 criado · estoque −460: a regra estava no handler, e o worker não passa por ele", "order #4520 created · stock −460: the rule lived in the handler, and the worker doesn't go through it"), False),
         caso({"erros": "http"}, L("HTTPException(409) dentro do worker · job vai para a fila morta com motivo \"HTTP 409\"", "HTTPException(409) inside the worker · job goes to the dead letter queue with reason \"HTTP 409\""), False),
         caso({}, L("EstoqueInsuficiente(disponivel=40, pedido=500) · job movido para revisão", "EstoqueInsuficiente(disponivel=40, pedido=500) · job moved to review"), True)]),
      teste(L("Rota nova esqueceu o try/except", "New route forgot the try/except"), "PUT /pedidos/4512/itens\n{\"item\":\"semente\",\"qtd\":500}",
        [caso({"validacao": ["nenhuma", "handler_tudo"]}, L("200 OK · a rota nova não copiou a checagem: 500 sementes reservadas, estoque −460", "200 OK · the new route didn't copy the check: 500 seeds reserved, stock −460"), False),
         caso({"erros": ["mapa", "http"]}, "409 Conflict · application/problem+json\n{\"type\": \"/erros/estoque-insuficiente\", \"disponivel\": 40}", True),
         caso({}, "500 Internal Server Error\nUnhandled exception: EstoqueInsuficiente", False)]),
      teste(L("Leitura do pedido", "Reading the order"), "GET /pedidos/4512",
        [caso({"resposta": "dto"}, "200 OK · {\"id\": \"4512\", \"status\": \"separado\", \"itens\": [...], \"total_centavos\": 23880}", True),
         caso({}, "200 OK · {\"id\": 4512, ..., \"custo_interno\": 3.10, \"operaria\": {\"senha_hash\": \"$2b$12$Qe...\"}}", False)])],
     {"validacao": "borda_dominio", "erros": "mapa", "resposta": "dto"},
     L("Pôr formato **e** regra no handler parece o mais seguro, mas a fila de reposição não passa pelo handler. A regra mora no domínio, o formato na borda. O domínio levantar HTTPException resolve as rotas e quebra o worker; o **mapa central** atende as duas bordas e cobre rotas que ainda nem existem. E só o DTO decide quais campos saem.", "Putting format **and** rule in the handler looks safest, but the restocking queue doesn't go through the handler. The rule lives in the domain, format at the edge. Having the domain raise HTTPException fixes the routes and breaks the worker; the **central map** serves both edges and covers routes that don't exist yet. And only the DTO decides which fields go out."),
     [L("Quais testes não passam por HTTP? O que eles exigem da regra?", "Which tests don't go through HTTP? What do they demand of the rule?"), L("Compare \"http\" e \"mapa\" no teste da fila.", "Compare \"http\" and \"mapa\" in the queue test.")])],
  escolha(L("A fila de reposição precisa criar pedidos com as mesmas regras da API. O que o worker deve fazer?", "The restocking queue needs to create orders with the same rules as the API. What should the worker do?"),
     [(L("Chamar POST http://localhost/pedidos para reaproveitar tudo", "Call POST http://localhost/pedidos to reuse everything"), False,
       L("Acrescenta rede, autenticação, timeout e serialização para chamar código que está no mesmo processo.", "It adds networking, authentication, timeouts and serialisation to call code that's in the same process.")),
      (L("Copiar as regras para o worker, com um teste para cada", "Copy the rules into the worker, with a test for each"), False,
       L("Duas cópias divergem na primeira mudança de regra, testadas ou não.", "Two copies diverge at the first rule change, tested or not.")),
      (L("Chamar o mesmo caso de uso CriarPedido, sem passar por HTTP", "Call the same CriarPedido use case, without going through HTTP"), True,
       L("Isso: o worker é só mais uma borda; ele monta a entrada, chama o domínio e trata os erros do seu jeito.", "Right: the worker is just another edge; it builds the input, calls the domain and handles errors its own way."))],
     L("Com a regra no domínio, cada forma de entrada (rota, fila, script) é uma **borda fina** que chama o mesmo caso de uso. Nada de cópia, nada de HTTP para falar consigo mesmo.", "With the rule in the domain, each entry point (route, queue, script) is a **thin edge** calling the same use case. No copies, no HTTP to talk to yourself."),
     [L("Onde a regra precisa estar para valer nos dois caminhos?", "Where must the rule be to apply on both paths?"), L("O worker e o handler são irmãos, não um dentro do outro.", "The worker and the handler are siblings, not one inside the other.")]),
  L("O handler traduz HTTP, o domínio decide, o repositório guarda; e a resposta tem formato próprio.", "The handler translates HTTP, the domain decides, the repository stores; and the response has its own shape."),
  [escolha(L("Onde mora a regra \"desconto de 10% acima de 100 sementes\"?", "Where does the rule \"10% off above 100 seeds\" live?"),
     [(L("No handler de POST /pedidos", "In the POST /pedidos handler"), False, L("A fila e outros chamadores ficariam sem desconto.", "The queue and other callers would get no discount.")),
      (L("No serviço de domínio", "In the domain service"), True, L("Isso: é regra de negócio.", "Right: it's a business rule.")),
      (L("No repositório, ao gravar", "In the repository, when saving"), False, L("Repositório guarda; não decide preço.", "The repository stores; it doesn't decide prices."))],
     L("Regra de negócio fica no domínio, valendo para todas as bordas.", "Business rules stay in the domain, applying to every edge."),
     [L("Vale também para pedidos da fila?", "Does it apply to queue orders too?"), L("Então não é HTTP.", "So it isn't HTTP.")])],
  resumo=L("Um handler gigante mistura HTTP, regra e banco, e a fila precisa das mesmas regras sem HTTP.", "A giant handler mixes HTTP, rules and database, and the queue needs the same rules without HTTP.")))

M.append(missao("m06b", 6, L("Testar sem a Estação Banco", "Testing without Estação Banco"), "ruth",
  L("Os testes de ConfirmarPedido levam 9 minutos, falham toda noite entre 23h50 e 00h10 e às vezes cobram de verdade no ambiente de testes da Estação Banco, que sai do ar às quintas. Na sexta da promoção, cada confirmação segurou uma conexão do banco por 4 s esperando o pagamento, e o pool de 20 conexões acabou às 19h03. A Ruth: \"Não é falta de servidor. É dependência no lugar errado.\"",
    "The ConfirmarPedido tests take 9 minutes, fail every night between 23:50 and 00:10 and sometimes make real charges on Estação Banco's test environment, which goes down on Thursdays. On sale Friday, each confirmation held a database connection for 4 s waiting for payment, and the pool of 20 connections ran out at 19:03. Ruth: \"It's not a lack of servers. It's dependencies in the wrong place.\""),
  L("Com **injeção de dependência**, o caso de uso recebe pelo construtor o que usa (relógio, repositório, porta de pagamento) em vez de criar ou importar direto. Nos testes entram **dublês**: relógio fixo, repositório em memória, gateway falso que responde aprovado, recusado ou timeout. O serviço externo fica atrás de um **adaptador** que implementa uma porta definida pelo domínio (Pagamentos.cobrar) e traduz os códigos do provedor para erros do domínio. A **transação** abre e fecha no caso de uso, que sabe quais escritas andam juntas; chamadas lentas a terceiros ficam **fora** dela. Cada camada tem seu teste: regra com dublês, adaptador contra um servidor HTTP falso, e poucos testes de ponta a ponta pela rota.",
    "With **dependency injection**, the use case receives what it uses (clock, repository, payment port) through its constructor instead of creating or importing it directly. In tests, **test doubles** step in: a fixed clock, an in-memory repository, a fake gateway that answers approved, declined or timeout. The external service sits behind an **adapter** that implements a port defined by the domain (Pagamentos.cobrar) and translates the provider's codes into domain errors. The **transaction** opens and closes in the use case, which knows which writes belong together; slow calls to third parties stay **outside** it. Each layer has its own tests: rules with doubles, the adapter against a fake HTTP server, and a few end-to-end tests through the route."),
  [termo(L("Injeção de dependência", "Dependency injection"), L("Passar as dependências para o objeto em vez de ele criá-las.", "Passing dependencies into an object instead of it creating them.")),
   termo(L("Dublê de teste", "Test double"), L("Substituto controlável de uma dependência: relógio fixo, repositório em memória, gateway falso.", "A controllable stand-in for a dependency: fixed clock, in-memory repository, fake gateway.")),
   termo(L("Porta e adaptador", "Port and adapter"), L("A porta é a interface que o domínio precisa; o adaptador a implementa falando com o serviço real.", "The port is the interface the domain needs; the adapter implements it by talking to the real service.")),
   termo(L("Unidade de trabalho", "Unit of work"), L("O escopo de uma transação, aberto e fechado pelo caso de uso.", "The scope of a transaction, opened and closed by the use case."))],
  [escolha(L("ConfirmarPedido recusa pedidos com mais de 30 min e lê datetime.now() lá dentro. Os testes falham perto da meia-noite. Qual é a correção?", "ConfirmarPedido rejects orders older than 30 min and reads datetime.now() inside. The tests fail around midnight. What's the fix?"),
     [(L("Marcar o teste como instável e repetir 3 vezes no CI", "Mark the test as flaky and retry it 3 times in CI"), False,
       L("Esconde a dependência do relógio; o teste continua dependendo da hora em que roda.", "It hides the clock dependency; the test still depends on when it runs.")),
      (L("Injetar um Relogio e usar um relógio fixo nos testes", "Inject a Relogio and use a fixed clock in tests"), True,
       L("Isso: o teste escolhe \"agora = 10:00\" e \"pedido de 09:31\", e o resultado é sempre o mesmo.", "Right: the test picks \"now = 10:00\" and \"order from 09:31\", and the result is always the same.")),
      (L("Rodar a suíte de testes só em horário comercial", "Only run the test suite during business hours"), False,
       L("A regra continua sem teste para a virada do dia, que é justamente onde ela quebra.", "The rule still has no test for the day boundary, which is exactly where it breaks."))],
     L("O relógio é uma dependência como qualquer outra. Injetado, o teste controla o tempo, inclusive a meia-noite e a virada do ano, e roda em milissegundos sem esperar 30 minutos de verdade.", "The clock is a dependency like any other. Injected, the test controls time, including midnight and New Year, and runs in milliseconds without waiting a real 30 minutes."),
     [L("O que muda entre uma execução às 15h e outra às 23h55?", "What changes between a run at 15:00 and another at 23:55?"), L("Quem fornece o \"agora\" para o caso de uso?", "Who provides \"now\" to the use case?")]),
   classificar(L("Onde testar cada comportamento?", "Where should each behaviour be tested?"),
     [("dominio", L("Caso de uso, com dublês", "Use case, with doubles")), ("adaptador", L("Adaptador, contra servidor HTTP falso", "Adapter, against a fake HTTP server")), ("http", L("Rota HTTP, ponta a ponta", "HTTP route, end to end"))],
     [(L("Desconto de parceiro acima de 100 sementes", "Partner discount above 100 seeds"), "dominio"),
      (L("Pedido com mais de 30 min não pode ser confirmado", "An order older than 30 min can't be confirmed"), "dominio"),
      (L("Código R05 da Estação Banco vira PagamentoRecusado", "Estação Banco code R05 becomes PagamentoRecusado"), "adaptador"),
      (L("Timeout de 3 s do provedor vira PagamentoIndisponivel", "A 3 s provider timeout becomes PagamentoIndisponivel"), "adaptador"),
      (L("POST sem Idempotency-Key devolve 400 com problem details", "POST without Idempotency-Key returns 400 with problem details"), "http"),
      (L("EstoqueInsuficiente vira 409 com o type certo", "EstoqueInsuficiente becomes 409 with the right type"), "http")],
     L("Regra de negócio se testa no caso de uso, rápido e com dublês. A tradução do protocolo do provedor se testa no adaptador, simulando as respostas HTTP dele. Status, cabeçalhos e o mapa de erros se testam pela rota, em poucos testes de ponta a ponta.", "Business rules are tested in the use case, fast and with doubles. The translation of the provider's protocol is tested in the adapter, simulating its HTTP responses. Statuses, headers and the error map are tested through the route, in a few end-to-end tests."),
     [L("Que camada conhece \"R05\"? E \"409\"?", "Which layer knows about \"R05\"? And \"409\"?"), L("Regra pura não precisa de rede nem de HTTP para ser testada.", "A pure rule needs neither network nor HTTP to be tested.")]),
   numero(L("A suíte tem 600 testes de domínio. Com banco real e o ambiente de testes da Estação Banco, cada um leva 0,9 s. Com dublês em memória, 3 ms. Quantos segundos a suíte passa a levar?", "The suite has 600 domain tests. With a real database and Estação Banco's test environment, each takes 0.9 s. With in-memory doubles, 3 ms. How many seconds does the suite now take?"),
     1.8, L("600 × 0,003 s = **1,8 s**, contra 600 × 0,9 = 540 s (os 9 minutos). Uma suíte de 2 s roda a cada salvamento; uma de 9 minutos roda quando alguém lembra.", "600 × 0.003 s = **1.8 s**, versus 600 × 0.9 = 540 s (the 9 minutes). A 2 s suite runs on every save; a 9-minute one runs when someone remembers."),
     [L("Converta 3 ms para segundos.", "Convert 3 ms to seconds."), L("600 × 0,003.", "600 × 0.003.")], unidade=L("s", "s"), tolerancia=0.05,
     dica_erro=L("3 ms são 0,003 s.", "3 ms is 0.003 s.")),
   escolha(L("A Estação Banco responde HTTP 402 com {\"codigo\": \"R05\"} quando falta saldo. Onde essa resposta vira algo que o domínio entende?", "Estação Banco answers HTTP 402 with {\"codigo\": \"R05\"} when funds are insufficient. Where does that response become something the domain understands?"),
     [(L("No caso de uso, que confere se codigo == \"R05\"", "In the use case, which checks whether codigo == \"R05\""), False,
       L("O domínio fica preso a esse provedor; trocar de banco muda a regra de negócio.", "The domain gets tied to that provider; switching banks changes the business rule.")),
      (L("No handler HTTP da colônia, que já lida com status", "In the colony's HTTP handler, which already deals with statuses"), False,
       L("O handler fala com o cliente da colônia, não com o provedor; e o worker não passaria por ele.", "The handler talks to the colony's client, not the provider; and the worker wouldn't go through it.")),
      (L("No adaptador, que traduz para PagamentoRecusado", "In the adapter, translating to PagamentoRecusado"), True,
       L("Isso: só o adaptador conhece o protocolo do provedor; o domínio vê um erro do próprio vocabulário.", "Right: only the adapter knows the provider's protocol; the domain sees an error in its own vocabulary."))],
     L("A porta Pagamentos é definida **pelo domínio**, com os erros que ele entende. O adaptador da Estação Banco é a única peça que conhece 402, R05 e o timeout dela. Trocar de provedor é escrever outro adaptador, sem tocar na regra.", "The Pagamentos port is defined **by the domain**, with the errors it understands. The Estação Banco adapter is the only piece that knows about 402, R05 and its timeout. Switching provider means writing another adapter, without touching the rule."),
     [L("Se amanhã a colônia trocar de banco, que código deveria mudar?", "If the colony switches banks tomorrow, which code should change?"), L("Quem fala o protocolo do provedor?", "Who speaks the provider's protocol?")]),
   ordenar(L("Ordene os passos de ConfirmarPedido para que a cobrança lenta não segure conexão do banco e nada fique pela metade.", "Order the steps of ConfirmarPedido so the slow charge doesn't hold a database connection and nothing is left half-done."),
     [L("Handler valida o formato e chama o caso de uso", "Handler validates the format and calls the use case"),
      L("Transação 1: carrega o pedido, aplica a regra, marca \"aguardando pagamento\", commit", "Transaction 1: load the order, apply the rule, mark \"awaiting payment\", commit"),
      L("Fora de transação: Pagamentos.cobrar com Idempotency-Key do pedido", "Outside any transaction: Pagamentos.cobrar with the order's Idempotency-Key"),
      L("Transação 2: marca \"confirmado\" e baixa a reserva, commit", "Transaction 2: mark \"confirmed\" and settle the reservation, commit"),
      L("Handler converte o resultado em 200 ou no erro mapeado", "Handler turns the result into 200 or the mapped error")],
     L("As transações ficam curtas e no caso de uso; a chamada externa fica entre elas, sem conexão presa. Se o processo cair depois de cobrar, o pedido está \"aguardando pagamento\" e a nova tentativa cobra com a **mesma chave de idempotência**, sem cobrança dupla.", "Transactions stay short and inside the use case; the external call sits between them, with no connection held. If the process crashes after charging, the order is \"awaiting payment\" and the retry charges with the **same idempotency key**, with no double charge."),
     [L("Durante qual passo uma conexão do banco ficaria presa por 4 s?", "During which step would a database connection be held for 4 s?"), L("Comece e termine pelo handler; no meio, transação, cobrança, transação.", "Start and end with the handler; in the middle, transaction, charge, transaction.")]),
   escolha(L("Um teste do caso de uso confere que repo.save foi chamado exatamente 2 vezes, com os argumentos numa ordem específica. Depois de uma refatoração que não mudou comportamento nenhum, ele quebrou. O que melhorar?", "A use case test checks that repo.save was called exactly 2 times, with arguments in a specific order. After a refactor that changed no behaviour at all, it broke. What should improve?"),
     [(L("Conferir o estado final no repositório em memória", "Check the final state in the in-memory repository"), True,
       L("Isso: o teste afirma \"o pedido está confirmado e a reserva baixada\", não como o código chegou lá.", "Right: the test asserts \"the order is confirmed and the reservation settled\", not how the code got there.")),
      (L("Atualizar o mock a cada refatoração, faz parte", "Update the mock on every refactor, it comes with the territory"), False,
       L("Um teste que quebra sem bug ensina o time a ignorar testes vermelhos.", "A test that breaks without a bug teaches the team to ignore red tests.")),
      (L("Trocar o dublê pelo banco real para ficar fiel", "Swap the double for the real database to be faithful"), False,
       L("Volta aos 9 minutos e à fragilidade; o problema era o que o teste afirmava, não o dublê.", "Back to 9 minutes and flakiness; the problem was what the test asserted, not the double."))],
     L("Prefira **fakes** com estado (repositório em memória) e afirme o **resultado**. Mocks que verificam chamadas são úteis para efeitos sem estado visível (\"cobrou uma vez com esta chave\"), mas presos a detalhes internos, quebram a cada refatoração.", "Prefer stateful **fakes** (an in-memory repository) and assert the **outcome**. Mocks that verify calls are useful for effects with no visible state (\"charged once with this key\"), but tied to internal details they break on every refactor."),
     [L("O comportamento mudou?", "Did the behaviour change?"), L("O que um cliente da API perceberia: o número de chamadas ou o estado final?", "What would an API client notice: the number of calls or the final state?")]),
   bancada(L("Ajuste as dependências de ConfirmarPedido para a suíte ficar confiável e a promoção não derrubar o pool.", "Set up ConfirmarPedido's dependencies so the suite is reliable and the sale doesn't exhaust the pool."),
     [("relogio", L("Relógio", "Clock"),
       [("now", L("datetime.now() direto no serviço", "datetime.now() directly in the service")), ("injetado", L("Relogio injetado (fixo nos testes)", "injected Relogio (fixed in tests)"))]),
      ("pagamento", L("Pagamento", "Payment"),
       [("direto", L("cliente HTTP da Estação Banco dentro do serviço", "Estação Banco HTTP client inside the service")), ("porta", L("porta Pagamentos + adaptador; dublê nos testes", "Pagamentos port + adapter; double in tests"))]),
      ("transacao", L("Transação", "Transaction"),
       [("repositorio", L("cada save do repositório confirma sozinho", "each repository save commits on its own")),
        ("caso_dentro", L("no caso de uso, com a cobrança dentro", "in the use case, with the charge inside")),
        ("caso_fora", L("no caso de uso, cobrança entre duas transações curtas", "in the use case, charge between two short transactions"))])],
     {"relogio": "now", "pagamento": "direto", "transacao": "repositorio"},
     [teste(L("Teste: pedido de 29 min ainda vale (CI às 23h55)", "Test: a 29-min-old order is still valid (CI at 23:55)"), "pedido criado: 2026-03-14 09:31\nagora esperado: 2026-03-14 10:00\nConfirmarPedido(4512)",
        [caso({"relogio": "injetado"}, L("ok em 2 ms · relógio fixo em 10:00, pedido com 29 min", "ok in 2 ms · clock fixed at 10:00, order 29 min old"), True),
         caso({}, L("FALHOU · esperado \"confirmado\", obtido PedidoExpirado: o serviço leu o relógio real e o pedido tem 9 meses", "FAILED · expected \"confirmed\", got PedidoExpirado: the service read the real clock and the order is 9 months old"), False)]),
      teste(L("CI na quinta, sem a Estação Banco", "CI on Thursday, without Estação Banco"), "ConfirmarPedido(4512) com pagamento recusado",
        [caso({"pagamento": "porta"}, L("ok em 3 ms · GatewayFalso(\"recusado\") → PagamentoRecusado; pedido continua \"aguardando pagamento\"", "ok in 3 ms · GatewayFalso(\"recusado\") → PagamentoRecusado; order stays \"awaiting payment\""), True),
         caso({}, L("ERRO após 30 s · ConnectTimeout: sandbox.estacao-banco indisponível", "ERROR after 30 s · ConnectTimeout: sandbox.estacao-banco unavailable"), False)]),
      teste(L("Falha ao gravar a baixa da reserva", "Failure while settling the reservation"), "ConfirmarPedido(4512)\n(o segundo save falha: disco cheio no jardim de fungo)",
        [caso({"transacao": "repositorio"}, L("pedido #4512 \"confirmado\", reserva não baixada: o estoque mostra 40 e o pedido diz 12 reservadas", "order #4512 \"confirmed\", reservation not settled: stock shows 40 and the order says 12 reserved"), False),
         caso({}, L("rollback · confirmação e baixa da reserva desfeitas juntas; o pedido #4512 não fica pela metade", "rollback · confirmation and reservation settlement undone together; order #4512 isn't left half-done"), True)]),
      teste(L("Promoção: gateway com 4 s, 30 confirmações, pool de 20", "Sale: 4 s gateway, 30 confirmations, pool of 20"), "30 × POST /pedidos/{id}/confirmacao em 1 s",
        [caso({"transacao": "caso_dentro"}, L("20 conexões presas esperando a Estação Banco · GET /pedidos responde 503: tempo esgotado no pool", "20 connections stuck waiting for Estação Banco · GET /pedidos returns 503: pool timeout"), False),
         caso({}, L("cada conexão presa por ~15 ms · 30 confirmações em ~4,1 s, GET /pedidos normal", "each connection held for ~15 ms · 30 confirmations in ~4.1 s, GET /pedidos normal"), True)])],
     {"relogio": "injetado", "pagamento": "porta", "transacao": "caso_fora"},
     L("Relógio e pagamento injetados tornam o teste determinístico e independente da rede. A transação precisa ser do caso de uso, para que reserva e confirmação valham juntas, mas a cobrança de 4 s não pode acontecer **dentro** dela: com 20 conexões e 30 confirmações, o pool esgota e derruba até as leituras. Duas transações curtas com a cobrança no meio, protegida por chave de idempotência, resolvem os dois testes.", "Injected clock and payment make the test deterministic and network-independent. The transaction must belong to the use case, so reservation and confirmation hold together, but the 4 s charge can't happen **inside** it: with 20 connections and 30 confirmations, the pool runs dry and takes even reads down. Two short transactions with the charge between them, protected by an idempotency key, pass both tests."),
     [L("Qual teste reprova a transação no repositório? E qual reprova a cobrança dentro da transação?", "Which test fails the transaction in the repository? And which fails the charge inside the transaction?"), L("Quanto tempo cada conexão fica presa em cada opção?", "How long is each connection held in each option?")])],
  escolha(L("Um caso de uso novo, TransferirEstoque entre câmaras, é chamado pela rota POST /transferencias e por um job noturno da fila. Onde abrir e fechar a transação?", "A new use case, TransferirEstoque between chambers, is called by the POST /transferencias route and by a nightly queue job. Where should the transaction open and close?"),
     [(L("No handler HTTP, que começa e termina cada pedido", "In the HTTP handler, which starts and ends each request"), False,
       L("O job da fila não passa pelo handler: as duas escritas ficariam sem transação justamente à noite.", "The queue job doesn't go through the handler: the two writes would run without a transaction exactly at night.")),
      (L("No caso de uso, em volta das duas escritas", "In the use case, around the two writes"), True,
       L("Isso: quem sabe que \"tirar de uma câmara\" e \"pôr na outra\" andam juntas é o caso de uso; as duas bordas herdam isso.", "Right: the use case knows that \"take from one chamber\" and \"put in the other\" belong together; both edges inherit that.")),
      (L("No repositório, uma transação por save", "In the repository, one transaction per save"), False,
       L("Cada save confirma sozinho; uma queda entre os dois tira folhas de uma câmara sem pô-las na outra.", "Each save commits on its own; a crash between the two removes leaves from one chamber without putting them in the other."))],
     L("O limite da transação é uma decisão de negócio (\"o que precisa valer junto\"), então mora no **caso de uso**, que recebe a unidade de trabalho por injeção. Assim rota, fila e testes usam o mesmo limite.", "The transaction boundary is a business decision (\"what must hold together\"), so it lives in the **use case**, which receives the unit of work by injection. That way the route, the queue and the tests share the same boundary."),
     [L("Qual dos três lugares as duas bordas têm em comum?", "Which of the three places do both edges share?"), L("Quem sabe quais escritas andam juntas?", "Who knows which writes belong together?")]),
  L("Dependências entram pelo construtor, serviços externos ficam atrás de adaptadores e a transação mora no caso de uso, curta.", "Dependencies come in through the constructor, external services sit behind adapters, and the transaction lives in the use case, kept short."),
  [escolha(L("Por que não chamar o gateway de pagamento dentro da transação do banco?", "Why not call the payment gateway inside the database transaction?"),
     [(L("Porque a conexão fica presa enquanto o gateway responde", "Because the connection stays held while the gateway responds"), True, L("Isso: com gateway lento, o pool esgota.", "Right: with a slow gateway, the pool runs dry.")),
      (L("Porque o gateway desfaz a cobrança no rollback", "Because the gateway reverses the charge on rollback"), False, L("Pelo contrário: o rollback do banco não desfaz cobrança nenhuma.", "Quite the opposite: the database rollback reverses no charge at all.")),
      (L("Porque transação não aceita chamadas de rede", "Because transactions don't allow network calls"), False, L("Aceita; o problema é o custo de manter a transação aberta.", "They do; the problem is the cost of keeping the transaction open."))],
     L("Transação aberta prende conexão e travas; chamada externa lenta fica fora.", "An open transaction holds a connection and locks; slow external calls stay outside."),
     [L("O que fica ocupado enquanto a transação está aberta?", "What stays occupied while the transaction is open?"), L("Pense no pool de 20 conexões.", "Think of the pool of 20 connections.")])],
  resumo=L("Os testes dependem do relógio real e de um provedor externo, e a cobrança lenta esgota o pool do banco.", "Tests depend on the real clock and an external provider, and the slow charge exhausts the database pool.")))

# ---------- Oficina do mundo 6 ----------
_REL = 1773324000000          # 2026-03-12T14:00:00.000Z: relógio fixo no passado, para Date.now() não passar
_REL_ISO = "2026-03-12T14:00:00.000Z"
def _d6(estoque=40, **extra):
    return {"pedidos": {"4512": {"id": "4512", "item": "semente", "qtd": 12, "status": "aberto", "criadoEm": _REL - 10 * 60 * 1000,
                                 "custo_interno": 3.1, "operaria_hash": "$argon2id$v=19$m=65536,t=3,p=4$c2FsdA$9f2c"}},
            "estoque": {"semente": estoque}, **extra}
_PROB = {"Content-Type": "application/problem+json"}
def _conf(id="4512"):
    return _req("POST", f"/pedidos/{id}/confirmar")
def _fila(id="4512"):
    return _req("POST", "/fila/confirmacoes", None, {"id": id})

_M06C_INI1 = r'''// POST /pedidos/{id}/confirmar · tudo misturado no handler.
// Pedido em ctx.dados.pedidos[id] = { id, item, qtd, status, criadoEm, custo_interno, operaria_hash }
function tratar(pedido, ctx) {
  const m = pedido.metodo === "POST" && pedido.caminho.match(/^\/pedidos\/(\w+)\/confirmar$/);
  if (!m) return { status: 404, corpo: { erro: "rota desconhecida" } };
  const p = ctx.dados.pedidos[m[1]];
  if (!p) return { status: 404, corpo: { erro: "não achei" } };
  if (Date.now() - p.criadoEm > 30 * 60 * 1000) return { status: 400, corpo: { erro: "expirou" } };
  if (ctx.dados.estoque[p.item] < p.qtd) throw new Error("EstoqueInsuficiente");
  ctx.dados.estoque[p.item] -= p.qtd;
  p.status = "confirmado";
  p.confirmadoEm = Date.now();
  return { status: 200, corpo: p };
}

// TODO 1: confirmar(...) com a regra; não sabe o que é HTTP, só lança ErroDominio
// TODO 2: um MAPA único de código de erro → { status, type, title }
// TODO 3: devolva um DTO: id, item, qtd, status, confirmadoEm (ISO)
class ErroDominio extends Error {
  constructor(codigo) { super(codigo); this.codigo = codigo; }
}
'''

_M06C_SOL1 = r'''class ErroDominio extends Error {
  constructor(codigo) { super(codigo); this.codigo = codigo; }
}
const PRAZO_MS = 30 * 60 * 1000;

// Regra de negócio: recebe dados e a hora, devolve o novo estado ou lança ErroDominio.
function confirmar(p, emEstoque, agora) {
  if (!p) throw new ErroDominio("PedidoNaoEncontrado");
  if (p.status === "confirmado") throw new ErroDominio("PedidoJaConfirmado");
  if (agora - p.criadoEm > PRAZO_MS) throw new ErroDominio("PedidoExpirado");
  if (emEstoque < p.qtd) throw new ErroDominio("EstoqueInsuficiente");
  return { pedido: { ...p, status: "confirmado", confirmadoEm: agora }, restante: emEstoque - p.qtd };
}

// Borda HTTP: o único lugar que sabe que erro vira qual status.
const MAPA = {
  PedidoNaoEncontrado: { status: 404, type: "/erros/pedido-nao-encontrado", title: "Pedido não encontrado" },
  PedidoJaConfirmado: { status: 409, type: "/erros/pedido-ja-confirmado", title: "O pedido já foi confirmado" },
  PedidoExpirado: { status: 409, type: "/erros/pedido-expirado", title: "O pedido passou de 30 minutos" },
  EstoqueInsuficiente: { status: 409, type: "/erros/estoque-insuficiente", title: "Estoque insuficiente" },
};

function tratar(pedido, ctx) {
  const m = pedido.metodo === "POST" && pedido.caminho.match(/^\/pedidos\/(\w+)\/confirmar$/);
  if (!m) return { status: 404, corpo: { erro: "rota desconhecida" } };
  const { pedidos, estoque } = ctx.dados;
  const atual = pedidos[m[1]];
  try {
    const r = confirmar(atual, atual ? estoque[atual.item] ?? 0 : 0, ctx.agora());
    pedidos[r.pedido.id] = r.pedido;
    estoque[r.pedido.item] = r.restante;
    return { status: 200, corpo: paraDTO(r.pedido) };
  } catch (e) {
    if (!(e instanceof ErroDominio)) throw e;
    const { status, type, title } = MAPA[e.codigo];
    return { status, cabecalhos: { "Content-Type": "application/problem+json" }, corpo: { type, title, status } };
  }
}

function paraDTO(p) {
  return { id: p.id, item: p.item, qtd: p.qtd, status: p.status, confirmadoEm: new Date(p.confirmadoEm).toISOString() };
}
'''

_M06C_T1 = [
  {"nome": L("Confirma e devolve só o DTO", "Confirms and returns only the DTO"), "relogio": _REL, "dados": _d6(), "passos": [
    passo(_conf(), {"status": 200, "campos": {"id": "4512", "qtd": 12, "status": "confirmado", "confirmadoEm": _REL_ISO},
                    "naoTem": ["custo_interno", "operaria_hash"], "dados": {"estoque.semente": 28, "pedidos.4512.status": "confirmado"}})]},
  {"nome": L("Quem manda é o relógio injetado", "The injected clock is in charge"), "relogio": _REL, "dados": _d6(), "passos": [
    passo(_conf(), {"status": 409, "cabecalhos": _PROB, "campos": {"type": "/erros/pedido-expirado", "status": 409}, "dados": {"estoque.semente": 40}}, avancar=21 * 60)]},
  {"nome": L("Falta de estoque é 409 em problem details, não 500", "Missing stock is a 409 in problem details, not a 500"), "relogio": _REL, "dados": _d6(5), "passos": [
    passo(_conf(), {"status": 409, "cabecalhos": _PROB, "campos": {"type": "/erros/estoque-insuficiente", "status": 409},
                    "dados": {"estoque.semente": 5, "pedidos.4512.status": "aberto"}})]},
  {"nome": L("Confirmar duas vezes, e um pedido que não existe", "Confirming twice, and an order that doesn't exist"), "relogio": _REL, "dados": _d6(), "passos": [
    passo(_conf(), {"status": 200}),
    passo(_conf(), {"status": 409, "campos": {"type": "/erros/pedido-ja-confirmado"}, "dados": {"estoque.semente": 28}}),
    passo(_conf("9999"), {"status": 404, "cabecalhos": _PROB, "campos": {"type": "/erros/pedido-nao-encontrado"}})]},
]

_M06C_COMUM2 = r'''class ErroDominio extends Error {
  constructor(codigo) { super(codigo); this.codigo = codigo; }
}
const PRAZO_MS = 30 * 60 * 1000;

function confirmar(p, emEstoque, agora) {
  if (!p) throw new ErroDominio("PedidoNaoEncontrado");
  if (p.status === "confirmado") throw new ErroDominio("PedidoJaConfirmado");
  if (agora - p.criadoEm > PRAZO_MS) throw new ErroDominio("PedidoExpirado");
  if (emEstoque < p.qtd) throw new ErroDominio("EstoqueInsuficiente");
  return { pedido: { ...p, status: "confirmado", confirmadoEm: agora }, restante: emEstoque - p.qtd };
}

// Adaptador do jardim de fungo. Se ctx.dados.foraDoAr, cada chamada estoura como um banco fora do ar.
function repositorio(ctx) {
  const d = ctx.dados;
  const conferir = () => { if (d.foraDoAr) throw new Error("timeout no jardim de fungo (10.0.3.7:5432) após 3000 ms"); };
  return {
    buscar(id) { conferir(); return d.pedidos[id]; },
    emEstoque(item) { conferir(); return d.estoque[item] ?? 0; },
    salvar(p, restante) { conferir(); d.pedidos[p.id] = p; d.estoque[p.item] = restante; },
  };
}

// Caso de uso: liga a regra ao repositório e ao relógio. Não sabe quem chamou.
function executarConfirmacao(id, ctx) {
  const repo = repositorio(ctx);
  const atual = repo.buscar(id);
  const r = confirmar(atual, atual ? repo.emEstoque(atual.item) : 0, ctx.agora());
  repo.salvar(r.pedido, r.restante);
  return r.pedido;
}

const MAPA_HTTP = {
  PedidoNaoEncontrado: { status: 404, type: "/erros/pedido-nao-encontrado", title: "Pedido não encontrado" },
  PedidoJaConfirmado: { status: 409, type: "/erros/pedido-ja-confirmado", title: "O pedido já foi confirmado" },
  PedidoExpirado: { status: 409, type: "/erros/pedido-expirado", title: "O pedido passou de 30 minutos" },
  EstoqueInsuficiente: { status: 409, type: "/erros/estoque-insuficiente", title: "Estoque insuficiente" },
};

function problema({ status, type, title }) {
  return { status, cabecalhos: { "Content-Type": "application/problem+json" }, corpo: { type, title, status } };
}

function paraDTO(p) {
  return { id: p.id, item: p.item, qtd: p.qtd, status: p.status, confirmadoEm: new Date(p.confirmadoEm).toISOString() };
}
'''

_M06C_INI2 = r'''// Duas bordas para a mesma regra:
//   POST /pedidos/{id}/confirmar  ← o painel (HTTP)
//   POST /fila/confirmacoes {id}  ← a fila de reposição entrega cada mensagem aqui (push).
//     2xx = mensagem resolvida, a fila apaga; qualquer outro status = a fila entrega de novo mais tarde.
function tratar(pedido, ctx) {
  if (pedido.metodo !== "POST") return { status: 404, corpo: { erro: "rota desconhecida" } };
  const m = pedido.caminho.match(/^\/pedidos\/(\w+)\/confirmar$/);
  if (m) {
    try {
      return { status: 200, corpo: paraDTO(executarConfirmacao(m[1], ctx)) };
    } catch (e) {
      if (e instanceof ErroDominio) return problema(MAPA_HTTP[e.codigo]);
      return { status: 500, corpo: { erro: e.message, stack: e.stack } }; // TODO: não vaze detalhe
    }
  }
  // TODO: POST /fila/confirmacoes com a MESMA regra e a tradução da fila
  return { status: 404, corpo: { erro: "rota desconhecida" } };
}
''' + _M06C_COMUM2

_M06C_SOL2 = r'''function tratar(pedido, ctx) {
  if (pedido.metodo !== "POST") return { status: 404, corpo: { erro: "rota desconhecida" } };
  const m = pedido.caminho.match(/^\/pedidos\/(\w+)\/confirmar$/);
  if (m) return viaHttp(m[1], ctx);
  if (pedido.caminho === "/fila/confirmacoes") return viaFila(pedido.corpo, ctx);
  return { status: 404, corpo: { erro: "rota desconhecida" } };
}

// Borda HTTP: erro de domínio vira problem details; o resto vira 500 genérico (o detalhe vai para o log).
function viaHttp(id, ctx) {
  try {
    return { status: 200, corpo: paraDTO(executarConfirmacao(id, ctx)) };
  } catch (e) {
    if (e instanceof ErroDominio) return problema(MAPA_HTTP[e.codigo]);
    ctx.log("falha inesperada", e.message);
    return problema({ status: 500, type: "about:blank", title: "Internal Server Error" });
  }
}

// Borda da fila: erro de domínio não melhora repetindo, então descarta; falha de infraestrutura pede nova entrega.
function viaFila(msg, ctx) {
  try {
    executarConfirmacao(msg.id, ctx);
    return { status: 200, corpo: { resultado: "confirmado" } };
  } catch (e) {
    if (e instanceof ErroDominio) return { status: 200, corpo: { resultado: "descartado", motivo: e.codigo } };
    ctx.log("falha inesperada", e.message);
    return { status: 500, corpo: { resultado: "tentar de novo" } };
  }
}
''' + _M06C_COMUM2

_M06C_T2 = [
  {"nome": L("A fila usa a mesma regra", "The queue uses the same rule"), "relogio": _REL, "dados": _d6(), "passos": [
    passo(_fila(), {"status": 200, "campos": {"resultado": "confirmado"}, "dados": {"estoque.semente": 28, "pedidos.4512.status": "confirmado"}})]},
  {"nome": L("Mesma regra, duas traduções", "Same rule, two translations"), "relogio": _REL, "dados": _d6(5), "passos": [
    passo(_conf(), {"status": 409, "campos": {"type": "/erros/estoque-insuficiente"}}),
    passo(_fila(), {"status": 200, "campos": {"resultado": "descartado", "motivo": "EstoqueInsuficiente"}, "dados": {"estoque.semente": 5}})]},
  {"nome": L("Pela fila, o relógio injetado também manda", "Through the queue, the injected clock is in charge too"), "relogio": _REL, "dados": _d6(), "passos": [
    passo(_fila(), {"status": 200, "campos": {"resultado": "descartado", "motivo": "PedidoExpirado"}, "dados": {"estoque.semente": 40}}, avancar=21 * 60)]},
  {"nome": L("Jardim de fungo fora do ar: a fila tenta de novo", "Fungus garden down: the queue retries"), "relogio": _REL, "dados": _d6(foraDoAr=True), "passos": [
    passo(_fila(), {"status": 500})]},
  {"nome": L("Fora do ar no HTTP: 500 sem vazar detalhe", "Down over HTTP: a 500 without leaking details"), "relogio": _REL, "dados": _d6(foraDoAr=True), "passos": [
    passo(_conf(), {"status": 500, "cabecalhos": _PROB, "campos": {"type": "about:blank", "title": "Internal Server Error", "status": 500},
                    "naoTem": ["detail", "stack", "erro"]})]},
]

_M06C_INI3 = r'''// POST /pedidos/{id}/cancelamento · escreva a regra e a borda.
// Pedido em ctx.dados.pedidos[id] = { id, item, qtd, status, confirmadoEm, custo_interno }
function tratar(pedido, ctx) {
  // TODO
  return { status: 501, corpo: { erro: "não implementado" } };
}

class ErroDominio extends Error {
  constructor(codigo) { super(codigo); this.codigo = codigo; }
}

function problema({ status, type, title }) {
  return { status, cabecalhos: { "Content-Type": "application/problem+json" }, corpo: { type, title, status } };
}
'''

_M06C_SOL3 = r'''const PRAZO_MS = 2 * 60 * 60 * 1000;

// Regra: só pedido confirmado, e com menos de 2 h desde a confirmação.
function cancelar(p, agora) {
  if (!p) throw new ErroDominio("PedidoNaoEncontrado");
  if (p.status === "faturado") throw new ErroDominio("PedidoJaFaturado");
  if (p.status === "cancelado") throw new ErroDominio("PedidoJaCancelado");
  if (agora - p.confirmadoEm >= PRAZO_MS) throw new ErroDominio("PrazoEncerrado");
  return { ...p, status: "cancelado", canceladoEm: agora };
}

const MAPA = {
  PedidoNaoEncontrado: { status: 404, type: "/erros/pedido-nao-encontrado", title: "Pedido não encontrado" },
  PedidoJaFaturado: { status: 409, type: "/erros/pedido-ja-faturado", title: "Pedido já faturado" },
  PedidoJaCancelado: { status: 409, type: "/erros/pedido-ja-cancelado", title: "Pedido já cancelado" },
  PrazoEncerrado: { status: 409, type: "/erros/prazo-encerrado", title: "O prazo de cancelamento acabou" },
};

function tratar(pedido, ctx) {
  const m = pedido.metodo === "POST" && pedido.caminho.match(/^\/pedidos\/(\w+)\/cancelamento$/);
  if (!m) return { status: 404, corpo: { erro: "rota desconhecida" } };
  const { pedidos, estoque } = ctx.dados;
  try {
    const novo = cancelar(pedidos[m[1]], ctx.agora());
    pedidos[novo.id] = novo;
    estoque[novo.item] = (estoque[novo.item] ?? 0) + novo.qtd;
    return { status: 200, corpo: { id: novo.id, status: novo.status, canceladoEm: new Date(novo.canceladoEm).toISOString() } };
  } catch (e) {
    if (!(e instanceof ErroDominio)) throw e;
    return problema(MAPA[e.codigo]);
  }
}

class ErroDominio extends Error {
  constructor(codigo) { super(codigo); this.codigo = codigo; }
}

function problema({ status, type, title }) {
  return { status, cabecalhos: { "Content-Type": "application/problem+json" }, corpo: { type, title, status } };
}
'''

_D6C = {"pedidos": {
          "4512": {"id": "4512", "item": "semente", "qtd": 12, "status": "confirmado", "confirmadoEm": _REL - 3600 * 1000, "custo_interno": 3.1},
          "4513": {"id": "4513", "item": "semente", "qtd": 8, "status": "faturado", "confirmadoEm": _REL - 1800 * 1000, "custo_interno": 2.0}},
        "estoque": {"semente": 40}}
def _canc(id="4512"):
    return _req("POST", f"/pedidos/{id}/cancelamento")

_M06C_T3 = [
  {"nome": L("Cancela no prazo e devolve ao estoque", "Cancels within the window and returns stock"), "relogio": _REL, "dados": _D6C, "passos": [
    passo(_canc(), {"status": 200, "campos": {"id": "4512", "status": "cancelado", "canceladoEm": _REL_ISO}, "naoTem": ["custo_interno"],
                    "dados": {"estoque.semente": 52, "pedidos.4512.status": "cancelado"}})]},
  {"nome": L("Duas horas, contadas pelo relógio injetado", "Two hours, counted by the injected clock"), "relogio": _REL, "dados": _D6C, "passos": [
    passo(_canc(), {"status": 409, "cabecalhos": _PROB, "campos": {"type": "/erros/prazo-encerrado"}, "dados": {"estoque.semente": 40}}, avancar=3600)]},
  {"nome": L("Pedido faturado não se cancela", "An invoiced order can't be cancelled"), "relogio": _REL, "dados": _D6C, "passos": [
    passo(_canc("4513"), {"status": 409, "campos": {"type": "/erros/pedido-ja-faturado"}, "dados": {"estoque.semente": 40, "pedidos.4513.status": "faturado"}})]},
  {"nome": L("Cancelar de novo não devolve o estoque duas vezes", "Cancelling again doesn't return stock twice"), "relogio": _REL, "dados": _D6C, "passos": [
    passo(_canc(), {"status": 200}),
    passo(_canc(), {"status": 409, "campos": {"type": "/erros/pedido-ja-cancelado"}, "dados": {"estoque.semente": 52}})]},
  {"nome": L("Pedido que não existe", "An order that doesn't exist"), "relogio": _REL, "dados": _D6C, "passos": [
    passo(_canc("9999"), {"status": 404, "cabecalhos": _PROB, "campos": {"type": "/erros/pedido-nao-encontrado", "status": 404}})]},
]

_MAPA6 = tabela([L("Erro de domínio", "Domain error"), L("Status", "Status"), L("type", "type")],
  [["PedidoNaoEncontrado", "404", "/erros/pedido-nao-encontrado"],
   ["PedidoJaConfirmado", "409", "/erros/pedido-ja-confirmado"],
   ["PedidoExpirado", "409", "/erros/pedido-expirado"],
   ["EstoqueInsuficiente", "409", "/erros/estoque-insuficiente"]],
  L("O mapa da borda HTTP (problem details com Content-Type: application/problem+json)", "The HTTP edge's map (problem details with Content-Type: application/problem+json)"))

M.append(missao("m06c", 6, L("Oficina: a regra que não sabe o que é HTTP", "Workshop: the rule that doesn't know what HTTP is"), "ada",
  L("Quarta, 14h. A confirmação de pedido ainda é um handler de 60 linhas que usa Date.now(), lança Error(\"EstoqueInsuficiente\") (que vira 500) e devolve o pedido inteiro com custo_interno e o hash da operária. A fila de reposição precisa confirmar pedidos também, e o Tico já abriu o editor para copiar o handler. A Ada fecha o notebook do Tico com cuidado: \"Desta vez a regra sai do handler antes de alguém copiar. E o teste vai rodar num relógio parado em março, para ninguém depender da hora de verdade.\"",
    "Wednesday, 14:00. Order confirmation is still a 60-line handler that uses Date.now(), throws Error(\"EstoqueInsuficiente\") (which becomes a 500) and returns the whole order with custo_interno and the worker's hash. The restocking queue needs to confirm orders too, and Tico has already opened the editor to copy the handler. Ada gently closes Tico's laptop: \"This time the rule leaves the handler before anyone copies it. And the test will run on a clock stopped in March, so nobody depends on the real time.\""),
  L("A **regra de negócio** vira uma função que recebe dados e a hora e devolve o novo estado ou lança um **erro de domínio** (um código, como EstoqueInsuficiente, sem status HTTP). Ela não lê relógio global, não toca no banco e não monta resposta, então dá para testá-la com qualquer relógio e qualquer repositório. Cada **borda** traduz: o handler HTTP tem **um único mapa** de erro para status em problem details (RFC 9457) e devolve um **DTO**; a borda da fila traduz os mesmos erros de outro jeito (erro de domínio não melhora repetindo, então é descartado; falha de infraestrutura pede nova entrega). Erro que não é de domínio vira 500 genérico, com o detalhe só no log. Nesta oficina, o relógio do teste está parado em 12/03/2026: quem usar Date.now() reprova.",
    "The **business rule** becomes a function that takes data and the time and returns the new state or throws a **domain error** (a code, such as EstoqueInsuficiente, with no HTTP status). It doesn't read a global clock, touch the database or build a response, so it can be tested with any clock and any repository. Each **edge** translates: the HTTP handler has **a single map** from error to status in problem details (RFC 9457) and returns a **DTO**; the queue's edge translates the same errors differently (a domain error won't improve by retrying, so it's discarded; an infrastructure failure asks for redelivery). An error that isn't a domain error becomes a generic 500, with the details only in the log. In this workshop, the test clock is stopped on 12/03/2026: anyone using Date.now() fails."),
  [termo(L("Erro de domínio", "Domain error"), L("Um erro com nome de negócio (EstoqueInsuficiente) que a regra lança sem saber de HTTP.", "An error with a business name (EstoqueInsuficiente) that the rule throws without knowing about HTTP.")),
   termo(L("Borda", "Edge"), L("O código que recebe o mundo de fora (rota, fila) e traduz entrada e erros para a regra e de volta.", "The code that receives the outside world (route, queue) and translates input and errors to the rule and back.")),
   termo(L("DTO", "DTO"), L("O formato de resposta escolhido para a API, montado campo a campo a partir da entidade.", "The response shape chosen for the API, built field by field from the entity."))],
  [oficina(L("Tire a regra do handler. Escreva confirmar(pedido, emEstoque, agora): pedido inexistente, já confirmado, com mais de 30 min desde criadoEm ou sem estoque lança ErroDominio com o código; senão devolve o pedido confirmado e o estoque restante. O handler usa ctx.agora(), grava o resultado, traduz os erros pelo mapa da tabela e devolve só id, item, qtd, status e confirmadoEm (em ISO 8601).",
       "Take the rule out of the handler. Write confirmar(pedido, emEstoque, agora): a missing order, one already confirmed, one more than 30 min past criadoEm or without enough stock throws ErroDominio with the code; otherwise it returns the confirmed order and the remaining stock. The handler uses ctx.agora(), saves the result, translates errors through the table's map and returns only id, item, qtd, status and confirmadoEm (in ISO 8601)."),
     _M06C_INI1, _M06C_T1, _M06C_SOL1,
     L("Com a hora como parâmetro, a regra obedece ao relógio que quem chama escolher: o teste parado em março passa, e o de 21 min depois expira. O throw new Error virava 500 porque nenhuma borda sabia o que ele significava; um ErroDominio com código tem uma linha no mapa. E o DTO é montado campo a campo: o próximo campo interno que entrar na tabela não sai na API.",
       "With the time as a parameter, the rule follows whatever clock the caller chooses: the test stopped in March passes, and the one 21 min later expires. The throw new Error became a 500 because no edge knew what it meant; an ErroDominio with a code has a line in the map. And the DTO is built field by field: the next internal field added to the table won't leak through the API."),
     [L("Quais linhas do handler original dependem de HTTP, e quais são regra?", "Which lines of the original handler depend on HTTP, and which are the rule?"),
      L("function confirmar(p, emEstoque, agora) { if (!p) throw new ErroDominio(\"PedidoNaoEncontrado\"); ... return { pedido: { ...p, status: \"confirmado\", confirmadoEm: agora }, restante: emEstoque - p.qtd }; }", "function confirmar(p, emEstoque, agora) { if (!p) throw new ErroDominio(\"PedidoNaoEncontrado\"); ... return { pedido: { ...p, status: \"confirmado\", confirmadoEm: agora }, restante: emEstoque - p.qtd }; }")],
     contexto=_MAPA6),
   oficina(L("A fila de reposição entrega cada mensagem em POST /fila/confirmacoes com {\"id\": ...}: 2xx resolve a mensagem, qualquer outro status faz a fila entregar de novo. Use a mesma regra (executarConfirmacao). Na fila: sucesso → 200 {resultado: \"confirmado\"}; erro de domínio → 200 {resultado: \"descartado\", motivo: <código>}; outra falha → 500. No HTTP, falha que não é de domínio vira 500 com type \"about:blank\" e title \"Internal Server Error\", sem detail, stack nem mensagem do erro.",
       "The restocking queue delivers each message to POST /fila/confirmacoes with {\"id\": ...}: 2xx resolves the message, any other status makes the queue redeliver. Use the same rule (executarConfirmacao). On the queue: success → 200 {resultado: \"confirmado\"}; domain error → 200 {resultado: \"descartado\", motivo: <code>}; any other failure → 500. Over HTTP, a failure that isn't a domain error becomes a 500 with type \"about:blank\" and title \"Internal Server Error\", with no detail, stack or error message."),
     _M06C_INI2, _M06C_T2, _M06C_SOL2,
     L("A regra é a mesma; muda a tradução. EstoqueInsuficiente é 409 para o painel e \"descarte\" para a fila, porque entregar a mesma mensagem de novo não cria estoque. Já o jardim de fungo fora do ar é passageiro: a fila deve tentar de novo, então 500. Separar erro de domínio (instanceof ErroDominio) do resto é o que permite cada borda decidir certo. E o 500 do HTTP não leva o IP do banco para fora: o detalhe vai para ctx.log.",
       "The rule is the same; the translation changes. EstoqueInsuficiente is a 409 for the dashboard and a \"discard\" for the queue, because delivering the same message again doesn't create stock. A fungus garden that's down, though, is temporary: the queue should try again, so 500. Separating domain errors (instanceof ErroDominio) from everything else is what lets each edge decide correctly. And the HTTP 500 doesn't carry the database IP outside: the details go to ctx.log."),
     [L("Se a fila descartar a mensagem quando o banco está fora do ar, o que acontece com a reposição?", "If the queue discards the message when the database is down, what happens to the restock?"),
      L("function viaFila(msg, ctx) { try { executarConfirmacao(msg.id, ctx); ... } catch (e) { if (e instanceof ErroDominio) return { status: 200, ... }; return { status: 500, ... }; } }", "function viaFila(msg, ctx) { try { executarConfirmacao(msg.id, ctx); ... } catch (e) { if (e instanceof ErroDominio) return { status: 200, ... }; return { status: 500, ... }; } }")]),
   escolha(L("Alguém do time quer um teste para \"pedido com 31 min expira\". Com o seu código, qual é o teste mais direto e confiável?", "Someone on the team wants a test for \"an order 31 min old expires\". With your code, what's the most direct and reliable test?"),
     [(L("Subir o tratar, mandar POST /pedidos/4512/confirmar e conferir o 409", "Run tratar, send POST /pedidos/4512/confirmar and check for the 409"), False,
       L("Isso testa o mapa e a rota junto. Também vale ter, mas um 409 não diz qual regra falhou, e o teste depende do HTTP para provar uma regra que não depende.", "That tests the map and the route together. Worth having too, but a 409 doesn't say which rule failed, and the test depends on HTTP to prove a rule that doesn't.")),
      (L("Chamar confirmar com criadoEm 31 min antes de agora e esperar PedidoExpirado", "Call confirmar with criadoEm 31 min before agora and expect PedidoExpirado"), True,
       L("Isso: sem servidor, sem banco, sem relógio de verdade. A hora é só mais um argumento.", "Right: no server, no database, no real clock. The time is just another argument.")),
      (L("Trocar Date.now por um mock global e chamar o handler", "Replace Date.now with a global mock and call the handler"), False,
       L("O mock global só é preciso quando a regra lê o relógio escondido. Com a hora como parâmetro, ele é desnecessário e vaza entre testes.", "A global mock is only needed when the rule reads the clock behind your back. With the time as a parameter, it's unnecessary and leaks between tests."))],
     L("Regra pura se testa chamando a regra: entrada, hora, e o resultado ou o erro de domínio esperado. Os testes pela rota ficam para conferir a tradução (o mapa), em menor número.", "A pure rule is tested by calling the rule: input, time, and the expected result or domain error. Tests through the route are there to check the translation (the map), and there are fewer of them."),
     [L("Do que confirmar precisa para rodar?", "What does confirmar need in order to run?"),
      L("Um objeto de pedido, um número de estoque e um número de milissegundos.", "An order object, a stock number and a number of milliseconds.")])],
  oficina(L("Caso novo, com menos apoio: POST /pedidos/{id}/cancelamento. Regra: pedido inexistente → PedidoNaoEncontrado (404); faturado → PedidoJaFaturado (409); já cancelado → PedidoJaCancelado (409); 2 h ou mais desde confirmadoEm → PrazoEncerrado (409). Senão, o pedido fica cancelado com canceladoEm e a quantidade volta ao estoque. Erros em problem details com type /erros/<nome-em-kebab-case> (ex.: /erros/prazo-encerrado). Sucesso: 200 com id, status e canceladoEm (ISO), sem campos internos.",
       "New case, with less support: POST /pedidos/{id}/cancelamento. Rule: missing order → PedidoNaoEncontrado (404); invoiced → PedidoJaFaturado (409); already cancelled → PedidoJaCancelado (409); 2 h or more since confirmadoEm → PrazoEncerrado (409). Otherwise the order becomes cancelled with canceladoEm and the quantity goes back to stock. Errors in problem details with type /erros/<kebab-case-name> (e.g. /erros/prazo-encerrado). Success: 200 with id, status and canceladoEm (ISO), with no internal fields."),
     _M06C_INI3, _M06C_T3, _M06C_SOL3,
     L("O mesmo desenho, do zero: cancelar(p, agora) decide e lança ErroDominio; o handler busca, grava as duas mudanças (pedido e estoque) e traduz pelo mapa. Com a hora como parâmetro, o limite de 2 h é testável no milissegundo; com Date.now(), o teste dependeria de quando a suíte roda. E a segunda tentativa de cancelar é barrada pela regra, não por sorte: o estoque não volta duas vezes.",
       "The same design, from scratch: cancelar(p, agora) decides and throws ErroDominio; the handler looks up, saves both changes (order and stock) and translates through the map. With the time as a parameter, the 2 h limit is testable to the millisecond; with Date.now(), the test would depend on when the suite runs. And the second cancellation attempt is stopped by the rule, not by luck: stock doesn't come back twice."),
     [L("Comece pela função da regra, sem pensar em HTTP. Que entradas ela precisa?", "Start with the rule function, without thinking about HTTP. What inputs does it need?"),
      L("function cancelar(p, agora) { ...; if (agora - p.confirmadoEm >= 2 * 3600 * 1000) throw new ErroDominio(\"PrazoEncerrado\"); return { ...p, status: \"cancelado\", canceladoEm: agora }; }", "function cancelar(p, agora) { ...; if (agora - p.confirmadoEm >= 2 * 3600 * 1000) throw new ErroDominio(\"PrazoEncerrado\"); return { ...p, status: \"cancelado\", canceladoEm: agora }; }")]),
  L("A regra recebe dados e a hora e lança erros de domínio; cada borda traduz num só mapa e responde com um DTO.", "The rule takes data and the time and throws domain errors; each edge translates through a single map and replies with a DTO."),
  [escolha(L("A confirmação lança ErroDominio(\"EstoqueInsuficiente\"). Quem decide que isso vira 409?", "Confirmation throws ErroDominio(\"EstoqueInsuficiente\"). Who decides that becomes a 409?"),
     [(L("O mapa da borda HTTP, num lugar só", "The HTTP edge's map, in a single place"), True, L("Isso: a regra só dá nome ao erro; cada borda traduz.", "Right: the rule only names the error; each edge translates.")),
      (L("A própria regra, ao lançar o erro com status 409", "The rule itself, by throwing the error with status 409"), False, L("Aí a fila herda um status HTTP que não significa nada para ela.", "Then the queue inherits an HTTP status that means nothing to it.")),
      (L("Cada handler, no seu try/catch", "Each handler, in its own try/catch"), False, L("É assim que o mesmo erro vira 409 numa rota e 500 na outra.", "That's how the same error becomes 409 on one route and 500 on another."))],
     L("Erro de domínio tem nome; status é tradução da borda, feita num só mapa.", "A domain error has a name; the status is the edge's translation, done in a single map."),
     [L("A fila entende status HTTP?", "Does the queue understand HTTP status codes?"), L("Quantos lugares deveriam saber que EstoqueInsuficiente é 409?", "How many places should know EstoqueInsuficiente is a 409?")]),
   escolha(L("O jardim de fungo saiu do ar e a mensagem da fila falhou. O que a borda da fila responde?", "The fungus garden went down and the queue message failed. What does the queue's edge reply?"),
     [(L("200 descartado, para a fila não acumular mensagens", "200 discarded, so the queue doesn't pile up messages"), False, L("A reposição se perde para sempre por uma falha passageira.", "The restock is lost forever over a temporary failure.")),
      (L("409, como o painel recebe nos erros de negócio", "409, as the dashboard gets for business errors"), False, L("Não é erro de negócio, e para a fila qualquer não-2xx só quer dizer \"entregue de novo\".", "It isn't a business error, and to the queue any non-2xx just means \"redeliver\".")),
      (L("500, para a fila entregar de novo mais tarde", "500, so the queue redelivers later"), True, L("Isso: falha de infraestrutura é passageira; repetir pode dar certo.", "Right: an infrastructure failure is temporary; retrying may succeed."))],
     L("Erro de domínio não melhora repetindo; falha de infraestrutura pode melhorar.", "A domain error won't improve by retrying; an infrastructure failure might."),
     [L("Repetir daqui a 1 minuto pode dar certo?", "Could retrying in a minute succeed?"), L("Compare com estoque insuficiente: repetir cria estoque?", "Compare with insufficient stock: does retrying create stock?")])],
  resumo=L("Escrever a regra de confirmação fora do HTTP, com erros de domínio traduzidos por cada borda e respostas em DTO.", "Writing the confirmation rule outside HTTP, with domain errors translated by each edge and responses as DTOs."),
  oficina=True))
