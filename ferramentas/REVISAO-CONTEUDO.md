# Revisão de conteúdo do Ant.api (atos 1 a 4 e projeto final)

Revisor: engenheiro de back-end sênior. Escopo: só o conteúdo de `ato1.py`, `ato2.py`, `ato3.py`, `ato4.py` e `projeto_final.py`. Nenhum arquivo do curso foi editado.

## Veredito geral

O conteúdo é bom e já está no nível profissional na maior parte dos mundos. Os casos são reais, as bancadas exigem decisão de verdade e quase todas as contas batem (conferi as 30 respostas numéricas). Os pontos que os autores marcaram como incertos estão, em geral, corretos. Confirmei na fonte: o rascunho IETF do Idempotency-Key (versão -09) recomenda 400, 422 e 409; a Stripe usa tolerância de 5 min e assina de novo cada reentrega, com novo `t`; o GUID de `X-GitHub-Delivery` não muda na reentrega; e a RFC 9745 usa `@epoch`. Há poucos erros técnicos de fato, e quase todos são inconsistências dentro das próprias simulações: a ordem `id desc` na paginação, as ondas do backoff, o log de ack da fila, a conta "5 vezes" e um epoch de Sunset com o ano errado. O que falta de mais importante para um profissional é: validação de JWT (alg/aud/iss/kid) e PKCE no mundo 5; escopo da chave de idempotência por cliente; Idempotency-Key nas novas tentativas de cobrança (mundo 8 e projeto final); o lado emissor de webhooks com SSRF (API7:2023); expand/contract de banco no rollout; e amostragem de traces e SLO/burn rate. O mundo 7 ("Performance") ficou só com cache e limite de taxa.

Contagem: **12 erros** (itens 1–12), **25 lacunas** (13–37), **8 de texto** (38–45).

---

## Erros (corrigir)

**1. ato1.py, m03b, bancada, teste "Lote importado", caso que passa**
- Trecho: `"#4602 fecha a página 1; #4603 e #4604 abrem a página 2"`, com a ordenação `criado_em desc, id desc`.
- Problema: com desempate `id desc`, os empatados saem na ordem #4604, #4603, #4602. Então #4602 vem **depois** dos outros dois. Se #4602 fecha a página 1, os outros dois já estavam nela. A resposta "certa" contradiz a ordem configurada.
- Correção PT: `"#4604 e #4603 fecham a página 1; #4602 abre a página 2 (cursor = (23:00:00.120, 4603))"`
- EN: `"#4604 and #4603 close page 1; #4602 opens page 2 (cursor = (23:00:00.120, 4603))"`
- Ajuste também o enunciado do teste para não sugerir a ordem crescente.

**2. ato3.py, m08b, escolha "backoff sem jitter" (troca, explicação) e bancada (caso `espera: exp`)**
- Trecho: ondas em `14:05:02, :04, :08`.
- Problema: com base 2 s e multiplicador 2, quem falha em 14:05:00 volta em :02. Falha de novo, espera 4 s e volta em :06. Depois espera 8 s e volta em :14. Os instantes :02, :04, :08 correspondem a esperas de 2, 2 e 4 s, o que não é a política descrita.
- Correção: trocar por `14:05:02`, `14:05:06`, `14:05:14` no gráfico da troca (linhas `14:05:04` → `14:05:06` e `14:05:08` → `14:05:14`), no texto da explicação ("de novo em :06, :14…" / "again at :06, :14…") e no caso da bancada ("Ondas de 10.000 em 14:05:02, :06, :14" / "Waves of 10,000 at 14:05:02, :06, :14").

**3. ato3.py, m08a, numero "linha do tempo" (troca "Log dos workers")**
- Trecho: `worker-1 ... ack` dá certo; `worker-2/3 ... ack falhou: recibo expirado`.
- Problema: em filas com recibo, como o SQS, só o recibo do **último** recebimento apaga a mensagem com segurança. O recibo do worker-1 é o mais antigo, então o ack dele é o que falha. Além disso, com só 3 workers, a mensagem reaparece às 03:11:30 e é pega pelo primeiro worker livre às 03:14:00, o que daria um 4º e-mail.
- Correção: no log, `03:14:00 worker-1 ... e-mail enviado · ack falhou: recibo expirado`, `03:14:30 worker-2 ... ack falhou: recibo expirado` e `03:15:00 worker-3 ... e-mail enviado · ack (recibo mais recente)`. Acrescente à explicação: "o recibo vale só para o último recebimento; acks de quem recebeu antes falham" / "the receipt is only valid for the latest receive; acks from earlier receivers fail".

**4. ato4.py, m11a, transferência (pagamento de 2 a 8 s), opção "Subir o orçamento para 10 s"**
- Trecho: `"pela lei de Little, o pool precisa de 5 vezes mais espaço"`.
- Problema: o orçamento atual é de 3 s. Passar para 10 s exige 10/3 ≈ 3,3 vezes mais conexões, e não 5 vezes. O 5× viria do timeout de 2 s de outro exercício.
- Correção PT: `"pela lei de Little, o pool precisa de cerca de 3,3 vezes mais conexões (10 s ÷ 3 s), e o usuário espera."`
- EN: `"by Little's law, the pool needs about 3.3 times as many connections (10 s ÷ 3 s), and the user waits."`

**5. ato4.py, m12a, escolha "Quais cabeçalhos estão corretos?", 3ª opção**
- Trecho: `Sunset: @1782863999`.
- Problema: 1782863999 é 30/06/**2026** 23:59:59, antes da Deprecation de 01/12/2026. A opção errada fica errada por dois motivos (formato e ano), e o exercício perde a precisão.
- Correção: `Sunset: @1814399999` (30/06/2027 23:59:59 UTC), nas duas línguas. Assim o único erro é o formato.

**6. ato1.py, m02a, bancada, teste "Parceira em Lisboa", caso padrão**
- Trecho: `"Criado em 3 de fevereiro? A biblioteca da parceira leu 14/03 como mês/dia, falhou e tentou de novo"`.
- Problema: a frase não fecha. Se a biblioteca "falhou", de onde saiu o 3 de fevereiro? O que acontece de verdade é um parser leniente, como o `SimpleDateFormat` do Java, rolar o mês 14 para fevereiro do ano seguinte.
- Correção PT: `"Criado em 3 de fevereiro de 2027 · a biblioteca leniente leu 14/03 como mês/dia e “rolou” o mês 14 para fevereiro do ano seguinte"`
- EN: `"Created on 3 February 2027 · the lenient library read 14/03 as month/day and “rolled” month 14 over into February of the next year"`

**7. ato3.py, m07a, bancada, teste "Preço mudou às 10:00", caso `catalogo: longo`**
- Trecho: `"Age: 61200 · girassol: 12 ← preço de ontem, válido até amanhã"`.
- Problema: com `max-age=86400` e `Age: 61200`, faltam 25.200 s (7 h). A cópia vale até cerca de 17:05 de hoje, e não até amanhã.
- Correção PT: `"200 · Age: 61200 · girassol: 12 ← preço de ontem, servido até as 17h05 de hoje"`; EN: `"... ← yesterday's price, served until 17:05 today"`.

**8. ato2.py, m06a, bancada, teste "Leitura do pedido", caso certo; e teste "Formato inválido"**
- Trechos: `{"id": 4512, ..., "total": 36.0}` e `"errors": [{"campo": "qtd", ...}]`.
- Problema: o próprio curso ensina, no m02a, id em string e dinheiro sem float. O total de 12 sementes a R$ 19,90 é 23880 centavos, e não 36,0. No m03a, o formato de erro usa `pointer`. A resposta "certa" contradiz regras já ensinadas.
- Correção: `"200 OK · {\"id\": \"4512\", \"status\": \"separado\", \"itens\": [...], \"total_centavos\": 23880}"` e `"errors": [{"pointer": "#/qtd", "detail": "deve ser inteiro"}]` (EN: `"must be an integer"`).

**9. ato2.py, m04b, transferência (POST /transferencias), opção "Guardar o 500 com a chave…" marcada como errada**
- Problema: discutível como está. É exatamente o que a Stripe faz na API v1: "retries with the same key return the saved response, including 500 errors". O motivo é que a Stripe não pode garantir que um 500 não deixou efeito parcial. A resposta do curso só vale **porque** a chave está na mesma transação e houve rollback. Do jeito que está, o aluno aprende que a Stripe faz errado.
- Correção: manter a resposta certa e trocar a explicação da opção errada. PT: `"Funciona quando não se sabe se houve efeito (a Stripe v1 guarda até o 500 por isso). Aqui o rollback garante que nada foi gravado, então bloquear a chave só obriga o cliente a inventar outra e perde a proteção contra a repetição concorrente."` EN: `"That's right when you can't tell whether there was an effect (Stripe v1 stores even the 500 for that reason). Here the rollback guarantees nothing was saved, so locking the key only forces the client to invent another and loses protection against the concurrent retry."`

**10. ato2.py, m05a, escolha "rotação de refresh token", explicação**
- Trecho: `"É a recomendação das boas práticas de segurança do OAuth, adotada no OAuth 2.1."`
- Problema: impreciso. A RFC 9700 (OAuth 2.0 Security BCP, 2025) e o OAuth 2.1 exigem, **para clientes públicos**, refresh token **restrito ao remetente** (DPoP/mTLS) **ou** rotação com detecção de reuso. A rotação não é obrigatória para todos. Falta também o falso positivo comum: duas abas ou uma nova tentativa de rede reusando o mesmo refresh.
- Correção PT: `"... revoga a família inteira. A RFC 9700 e o OAuth 2.1 exigem isso (ou refresh token restrito ao remetente, com DPoP ou mTLS) para clientes públicos, como apps e SPAs. Na prática, muitos servidores dão alguns segundos de tolerância para a corrida legítima de duas abas."` EN: `"... revokes the whole family. RFC 9700 and OAuth 2.1 require this (or a sender-constrained refresh token, via DPoP or mTLS) for public clients such as apps and SPAs. In practice, many servers allow a few seconds' grace for the legitimate race between two tabs."`

**11. ato2.py, m05a, escolha "painel web e Ipê", explicação; e `ideia`**
- Trecho: `"HttpOnly protege de XSS"` / `"HttpOnly protects against XSS"`.
- Problema: HttpOnly impede que um XSS **leia** o cookie, mas não impede que o XSS faça pedidos em nome da pessoa no mesmo navegador.
- Correção PT: `"HttpOnly impede que um XSS leia o cookie (mas não que ele faça pedidos como a pessoa)"`; EN: `"HttpOnly stops XSS from reading the cookie (though not from making requests as the user)"`.

**12. ato1.py, m01b, `ideia`**
- Trecho: `"**Content-Type** descreve o corpo que o cliente **mandou**"`.
- Problema: Content-Type descreve o corpo **da mensagem em que aparece**, seja pedido ou resposta (o `termo` está certo). A ideia induz a pensar que é só um cabeçalho de pedido, e logo depois o aluno vê `Content-Type: application/problem+json` em respostas.
- Correção PT: `"**Content-Type** descreve o corpo da própria mensagem: no pedido, o que o cliente mandou (se o servidor não aceita, 415); na resposta, o que o servidor devolveu."` EN: `"**Content-Type** describes the body of the message it's on: in a request, what the client sent (if the server won't accept it, 415); in a response, what the server returned."`

---

## Superficial ou lacuna (aprofundar)

**13. ato2.py, m05a/m05b: validação de JWT ausente (lacuna mais séria do mundo 5).** O curso diz que o JWT "é conferido pela assinatura", mas nunca o que conferir. Proposta: um exercício `multipla` ou uma bancada no m05a. PT: "Ao validar um JWT, o servidor deve: fixar o algoritmo esperado (recusar `alg: none` e a troca RS256→HS256); conferir `iss`, `aud`, `exp` e `nbf`, com tolerância de relógio de segundos; escolher a chave pelo `kid` num JWKS com cache e rotação." EN: "When validating a JWT, the server must: pin the expected algorithm (reject `alg: none` and RS256→HS256 confusion); check `iss`, `aud`, `exp` and `nbf` with a clock leeway of seconds; pick the key by `kid` from a cached, rotating JWKS." As opções erradas reais são: confiar no `alg` do cabeçalho, não conferir `aud` (um token de outro serviço passa) e tolerância de 24 h.

**14. ato2.py, m05a: só aparece client credentials.** Falta o fluxo de app nativo/SPA: authorization code com **PKCE**, obrigatório no OAuth 2.1, e o fim do implicit e do password grant. Uma `escolha` resolve: "O app móvel da estação precisa de login do usuário. Qual fluxo?" Certo: authorization code + PKCE. Erradas: password grant (o app vê a senha) e implicit (token na URL).

**15. ato2.py, m04b: escopo da Idempotency-Key.** Falta dizer que a chave é única **por cliente autenticado** (e por rota). Duas colônias que usem `folha-77` não podem colidir, e um atacante não pode "ler" a resposta de outro cliente reusando a chave dele. O próprio rascunho -09 sugere uma chave composta com dados que só o servidor conhece. Proposta para a `ideia`. PT: "A chave vale dentro do cliente autenticado e da rota: o servidor guarda (cliente, rota, chave), nunca a chave sozinha." EN: "The key is scoped to the authenticated client and the route: the server stores (client, route, key), never the key alone." Vale também incluir um teste na bancada: "Colônia Serra usa a mesma chave folha-77".

**16. ato2.py, m04b, bancada: o 409 "em andamento" com a chave na mesma transação.** Se o registro da chave só é gravado no commit do pedido, a segunda tentativa não "vê" a primeira em andamento. Ela bloqueia na restrição de unicidade ou cria o duplicado, conforme o banco. Para responder 409 é preciso uma trava explícita (lock da chave, `NOWAIT`, advisory lock) ou um registro "em andamento" com prazo de recuperação. É exatamente o desenho que a última `escolha` do m04b chama de errado. Proposta: na explicação da bancada, acrescentar "a unicidade da chave no banco serializa as tentativas; para responder 409 em vez de esperar, use uma trava sem espera" / "the key's uniqueness constraint serialises attempts; to answer 409 instead of waiting, use a no-wait lock". Na escolha final, mudar a opção errada para "... noutro, **sem prazo de recuperação**", para não condenar o padrão usado pela própria Stripe (recovery points).

**17. ato3.py, m08b: nova tentativa de cobrança sem Idempotency-Key.** O worker de cobrança repete em timeout, e a bancada tem "timeout de 10 s, depois 201 na 2ª tentativa". Timeout não quer dizer que a cobrança não aconteceu. O m11a ensina justamente isso ("Timeout num POST /reservas sem Idempotency-Key → não repetir"). Proposta: no classificar do m08b, trocar "Timeout de conexão depois de 10 s" por "Timeout depois de 10 s, com Idempotency-Key do job"; na bancada, acrescentar ao enunciado "cada tentativa leva a mesma Idempotency-Key (o id do job)". PT da nota: "Repetir POST só é seguro com a mesma chave de idempotência em todas as tentativas." EN: "Retrying a POST is only safe with the same idempotency key on every attempt."

**18. projeto_final.py, decisão "Falha do parceiro"**
- Problema: a melhor opção (timeout de 2 s e 5 tentativas) para um serviço que "às vezes demora 30 s" vai cortar respostas legítimas e repetir uma criação de entrega, sem chave de idempotência.
- Correção do texto da opção de 13 pontos. PT: `"Timeout de 2 s, até 5 tentativas com backoff exponencial, jitter e a mesma Idempotency-Key, circuit breaker, e depois fila morta com alerta"`; EN: `"2 s timeout, up to 5 attempts with exponential backoff, jitter and the same Idempotency-Key, a circuit breaker, then dead letter with an alert"`.
- Comentário PT: `"Isso: falha rápido, repete com calma sem duplicar a entrega e não perde nada. Se os 30 s forem normais, peça ao parceiro uma API assíncrona."` EN: `"Yes: fail fast, retry calmly without duplicating the delivery and lose nothing. If 30 s is normal, ask the partner for an async API."`

**19. ato3.py, m08b: circuit breaker só aparece no mundo 11.** Com a Sul fora por 3 min e 10.000 jobs, o disjuntor (ou pausar o consumo da fila) é a ferramenta natural. Proposta: uma frase na `ideia`. PT: "Se o parceiro está fora, pare de consumir (disjuntor ou pausa da fila) em vez de queimar tentativas." EN: "If the partner is down, stop consuming (breaker or queue pause) rather than burning attempts." Vale também fazer uma referência cruzada ao mundo 11.

**20. ato3.py, m08a, classificar "efeitos do worker": e-mail com marca.** O texto sugere que a marca "e-mail de j-881 já enviado" gravada "junto com o efeito" resolve. E-mail e banco não ficam numa transação: se o processo cair entre o envio e a marca, sai um segundo e-mail. Proposta para a explicação. PT: "Para débito e extrato, a marca vai na mesma transação. Para e-mail, que é externo, use a chave de idempotência do provedor ou uma outbox: entre enviar e marcar ainda há uma janela." EN: "For the debit and the statement line, the marker goes in the same transaction. For email, which is external, use the provider's idempotency key or an outbox: there's still a window between sending and marking."

**21. ato3.py, m09a/m09b: só o lado receptor dos webhooks.** Um profissional também **emite** webhooks. Faltam: assinar e reassinar a cada tentativa, política de reentrega, desativar endpoint, rotação de segredo com assinaturas múltiplas (a Stripe manda um `v1` por segredo ativo, por até 7 dias) e, principalmente, **SSRF (OWASP API7:2023)**: a URL cadastrada pelo cliente pode apontar para `169.254.169.254` ou para a rede interna. Proposta: uma `escolha` no m09a. "Uma colônia cadastra `http://10.0.0.5/admin` como URL de webhook. O que o emissor faz?" Certo: "resolver o DNS e recusar IPs privados, loopback e link-local, exigir HTTPS e não seguir redirecionamentos". Vale citar também o padrão Standard Webhooks (`webhook-id`, `webhook-timestamp`, `webhook-signature`) como referência real.

**22. ato3.py, m09a, transferência GitHub.** Está correto, mas falta um dado: o GitHub **não reentrega sozinho** (a reentrega é manual ou por API), e o GUID de `X-GitHub-Delivery` é constante entre reentregas. Proposta para a explicação. PT: "O GUID se mantém na reentrega (manual, pelo painel ou pela API; o GitHub não reentrega sozinho), então a deduplicação por ele cobre replay e reentrega." EN: "The GUID stays the same on redelivery (manual, via the UI or API; GitHub doesn't redeliver automatically), so deduplicating on it covers both replay and redelivery."

**23. ato3.py, m09b: deduplicação atômica.** Falta dizer que o id processado precisa ser gravado **na mesma transação do efeito**, como no m04b. Senão, uma queda entre a baixa do estoque e o registro do id repete a baixa. Proposta: uma frase na explicação da bancada (PT/EN no mesmo molde do m04b).

**24. ato3.py, mundo 7 inteiro: "Performance" virou só cache e limite de taxa.** Ficaram de fora o N+1 numa API REST (aparece só no GraphQL e no m11b), compressão (`Accept-Encoding`/`Content-Encoding` e `Vary: Accept-Encoding`), tamanho de payload, pool e lei de Little (que só aparece no m11a) e o que são p50/p99. Proposta: trocar uma das `escolha` do m07b por um `numero` de lei de Little ("400 ms por consulta, 2.000 req/s: quantas conexões o banco precisa?" → 800), ou um caso de compressão (catálogo de 380 KB → ~60 KB com gzip, e o `Vary` que a CDN precisa).

**25. ato3.py, m07a: diretivas e CDNs reais.** Faltam `s-maxage` (vida diferente na CDN e no navegador), `stale-while-revalidate`/`stale-if-error` como diretivas HTTP (RFC 5861, informativa; o termo aparece no m07b só como técnica de aplicação) e **purga na escrita**. Falta também o aviso de que várias CDNs não respeitam `Vary` arbitrário e exigem configurar a chave de cache. Proposta para a explicação da bancada. PT: "Na prática, use `public, max-age=60, s-maxage=300, stale-while-revalidate=30` e purgue a URL na CDN quando o preço mudar. Confira se a sua CDN respeita `Vary` ou se a chave de cache precisa ser configurada nela." EN: "In practice, use `public, max-age=60, s-maxage=300, stale-while-revalidate=30` and purge the URL at the CDN when the price changes. Check whether your CDN honours `Vary` or whether the cache key has to be configured there."

**26. ato3.py, m07b, ordenar "escrita no cache-aside" e transferência.** "Apagar depois do commit" é **mais seguro**, mas não fecha a corrida clássica: um leitor lê o valor antigo antes do commit, o escritor apaga e o leitor grava o valor antigo depois. Proposta para a explicação. PT: "Apagar depois do commit fecha a janela maior, mas uma leitura lenta ainda pode regravar o valor antigo. Por isso o TTL continua sendo a rede de segurança, e chaves com versão (`catalogo:v42`) eliminam o problema." EN: "Deleting after commit closes the larger window, but a slow read can still write the old value back. That's why the TTL remains the safety net, and versioned keys (`catalogo:v42`) remove the problem."

**27. ato3.py, m07b: cabeçalhos de limite.** Vale citar os cabeçalhos `RateLimit`/`RateLimit-Policy` (rascunho IETF httpapi) e os `X-RateLimit-*` de GitHub e outros, para o cliente se regular **antes** do 429. Basta uma frase na `ideia`.

**28. ato4.py, m10a: ataques específicos de GraphQL.** Faltam **aliases e batching** (um único POST com 1.000 aliases de `login` contorna o limite de taxa por requisição, um problema conhecido da OWASP), introspecção ligada em produção e a nuance do GraphQL-over-HTTP: com `application/graphql-response+json`, erro de validação, como profundidade excedida, volta como 4xx, e não 200. Proposta: acrescentar à bancada um teste "1.000 aliases de `cupom(codigo: …)` num só POST", que só passa com limite de custo que conte aliases. Na explicação da escolha de monitoria, acrescentar: "com `application/graphql-response+json`, erros de pedido (sintaxe, validação) usam 4xx; erros de campo continuam 200 parcial" / "with `application/graphql-response+json`, request errors (syntax, validation) use 4xx; field errors stay as a partial 200".

**29. ato4.py, m10b: push para navegador e app.** Webhook resolve servidor a servidor, mas a tela de rastreio do app precisa de **SSE ou WebSocket** (ou push móvel). A palavra "Alternatives" pede pelo menos uma escolha sobre isso. Proposta: no classificar, "Tela de rastreio ao vivo no app" → nova categoria "SSE/WebSocket", ou uma `escolha` de transferência.

**30. ato4.py, m11b: amostragem de traces e SLO.** Com amostragem na cabeça a 1%, o trace lento da Boreal provavelmente **não foi guardado**. Profissionais usam amostragem de cauda (guardar traces lentos ou com erro). E o alerta "p99 > 800 ms em 5 min" é aceitável, mas o padrão de mercado é alerta por **taxa de queima do orçamento de erro** (SLO burn rate, livro de SRE do Google). Proposta: uma `escolha`. "O trace do pedido de 6 s não existe no coletor. Por quê?" Certo: "amostragem de 1% decidida na entrada; use amostragem de cauda para guardar lentos e com erro". Na explicação do alerta, acrescentar: "em produção madura, o alerta é pela queima do orçamento do SLO, em duas janelas (rápida e lenta)" / "in mature production, alert on SLO error-budget burn, over two windows (fast and slow)".

**31. ato4.py, m12a/m12b: migração de banco no rollout.** Canário e duas versões no ar exigem que o **esquema do banco sirva às duas versões ao mesmo tempo** (expand/contract: adicionar coluna, gravar nas duas, migrar leitores, só então remover). Sem isso, o "volta automática em 6 min" não funciona se a migração já apagou a coluna. Fica no nível da API, sem SQL, então cabe na fronteira com o Mole.sql. Proposta: um `ordenar` ou uma `escolha` no m12b. "A versão nova grava `valor_centavos`. Em que ordem?" Resposta: adicionar a coluna, escrever nas duas, ler da nova, parar de escrever na antiga e remover depois do Sunset.

**32. ato2.py, m05b: BOLA em listagens e filtros.** Todos os exemplos são de objeto por id. Muitos vazamentos reais vêm de `GET /pedidos?colonia=atlas` ou de `?cliente_id=` em listagens e exportações. Proposta: um item a mais no classificar: "Token da Ipê em `GET /pedidos?colonia=atlas`" → BOLA, com a explicação "listagem também filtra pela colônia do token, nunca pelo parâmetro".

**33. ato1.py, m03a: limites de recurso na validação.** A borda valida tipo e faixa, mas não fala de tamanho máximo de string e de lista, profundidade de JSON nem número de itens. Isso pertence ao API4:2023 (Unrestricted Resource Consumption). Também falta discutir "recusar campo desconhecido versus descartar em silêncio" (a bancada descarta `papel` com 201). Proposta: um item no classificar do m03a ("lista `itens` com 50.000 elementos" → 422 ou 413 pelo limite do esquema), e uma frase na explicação da bancada. PT: "Descartar campo desconhecido é aceitável em leitura tolerante; para campos sensíveis como `papel`, muitas APIs preferem recusar com 422, para o integrador ver o erro." EN: "Dropping unknown fields is acceptable for tolerant reading; for sensitive fields such as `papel`, many APIs prefer to reject with 422 so the integrator sees the error."

**34. ato1.py, m03b: custo do total e cursor que expira.** Falta dizer que um `total` exato (contar tudo) custa caro em tabelas grandes e costuma ser omitido ou estimado, e que cursores podem expirar (410 ou 400) se a ordenação mudar. Uma frase na `ideia` basta.

**35. ato1.py, m02a: dinheiro em "centavos".** Generalize para **unidade menor da moeda (ISO 4217)**: o iene não tem casas decimais e o dinar do Bahrein tem 3. PT: "dinheiro como inteiro na unidade menor da moeda (centavos no real; o iene não tem casas decimais)". EN: "money as an integer in the currency's minor unit (cents for the real; the yen has no decimals)". Também vale uma frase sobre **fuso versus offset**: para eventos futuros locais, como "entrega às 9h em Lisboa", guarde o fuso IANA (`Europe/Lisbon`), e não só o offset.

**36. ato1.py, m01b, escolha 308.** Correto, mas falta o aviso prático: muitos clientes HTTP de servidor não seguem redirect em POST, e o cabeçalho `Authorization` é descartado ao seguir redirect para outro host. Proposta para a explicação. PT: "Mesmo com 308, trate o redirect como ponte temporária: muitos clientes de servidor não seguem redirect em POST e descartam o Authorization ao mudar de host. Avise e meça quem ainda usa a rota velha." EN: "Even with 308, treat the redirect as a temporary bridge: many server-side clients don't follow redirects on POST and drop Authorization when the host changes. Announce it and measure who still uses the old route."

**37. Repetição entre mundos (aceitável, mas pode ser enxugada).** A diferença entre 401 e 403 aparece no m01b (classificar e revisão) e de novo no m05a (classificar, escolha, bancada e revisão). Idempotência dos métodos aparece no m01a (classificar, multipla e revisão) e de novo no m04b (classificar e revisão). Mass assignment aparece no m03a e de novo na transferência do m05b. Proposta: no m05a, trocar o classificar 401/403 pelo exercício de validação de JWT (item 13); no m04b, trocar o classificar de métodos por um item sobre escopo da chave (item 15). Assim o tempo vai para o que falta, sem perder a revisão espaçada.

---

## Texto

**38. ato2.py, m04b, abertura (tempos verbais).** PT: `"mas o cliente da Ipê desiste depois de 2,5 s e repetiu a chamada"` → `"mas o cliente da Ipê desistiu depois de 2,5 s e repetiu a chamada"`. EN: `"but Ipê's client gives up after 2.5 s and retried the call"` → `"but Ipê's client gave up after 2.5 s and retried the call"`.

**39. projeto_final.py, decisão "Entrada inválida", EN.** O inglês traduz rota e campo (`POST /orders`, `"qty"`), mas o resto do curso mantém `/pedidos` e `qtd` nos dois idiomas. EN: `"POST /pedidos arrives with \"qtd\": -5 and a \"preco\" field the client shouldn't send. What does the API do?"`. Na decisão "Pedido repetido", também: `"A POST /pedidos response got lost..."` e na opção `"POST /pedidos"`. Na decisão "Mudança", `"Add \"quantidade\" alongside, mark qtd..."` (o PT diz "quantidade"; o EN diz "quantity").

**40. projeto_final.py, decisão "Permissões", EN.** `"for orders that aren't hers"`: uma colônia é "it". EN: `"for orders that aren't its own"`.

**41. ato1.py, m01a, `ideia` e termo "Método seguro".** RFC 9110 lista GET, HEAD, OPTIONS **e TRACE** como seguros, e o m04b cita TRACE. Para não haver contradição entre mundos, PT: `"um método **seguro** (GET, HEAD, OPTIONS e o raro TRACE)"`; EN: `"a **safe** method (GET, HEAD, OPTIONS and the rarely used TRACE)"`.

**42. ato1.py, m03b, troca do cabeçalho Link.** O valor quebrado em duas linhas com recuo é um *obs-fold*, que a RFC 9112 tornou obsoleto. Como o aluno vai copiar, escreva numa linha só: `Link: <https://api.atlas/pedidos?cursor=...&limit=100>; rel="next", <https://api.atlas/pedidos?limit=100>; rel="first"`. Se quiser manter a quebra pela legibilidade, acrescente "(quebrado aqui só para leitura)".

**43. ato2.py, m05b, bancada, teste "Varredura".** Com `filtro: param`, a URL `/colonias/ipe/...` filtra pela Ipê, e o pedido da Atlas daria 404, e não "403/404". O caso padrão só é coerente com `filtro: id + alheio 403`. Ajuste do caso padrão. PT: `"403 / 404 · a diferença confirma quais ids existem em outra colônia: 1.900 ids mapeados"`; condicione o caso a `{"alheio": "403", "filtro": ["id", "token"]}` e acrescente um caso `{"filtro": "param"}` → `"404 / 404 por acaso: a URL é da Ipê; mas troque a URL para /colonias/atlas e o pedido volta (teste 1)"`.

**44. ato2.py, m04b, bancada, teste "Repetição concorrente".** `Retry-After: 1` num 409 não é proibido, mas a RFC 9110 só define a semântica de `Retry-After` para 503, 429 e 3xx. Sugestão para a explicação. PT: "(o Retry-After no 409 é convenção da API, não semântica padrão; documente)"; EN: "(Retry-After on a 409 is an API convention, not standard semantics; document it)".

**45. ato3.py, m09b, bancada, teste "Reentrega 26 h depois".** `"tentativa 6, 26 h após a primeira"` não bate com o calendário do próprio exercício numérico (a 6ª tentativa vem 10 h 36 min depois e a 7ª, 34 h 36 min depois). PT: `"evt_a40 estoque.baixa ×12 · tentativa 7, 34 h após a primeira"` e título `"Reentrega 34 h depois (queda da Atlas)"`; EN: `"attempt 7, 34 h after the first"` / `"Redelivery 34 h later (Atlas outage)"`. A explicação ("1 h não cobre a tentativa de 26 h") passa para 34 h.

---

### Conferências feitas

- Contas: todas as respostas `numero` conferidas (75, 6705, 7, 13, 20, 1.728.000, 20, 1,8, 88, 228, 800, 90, 2, 8, 62, 280, 34,6, 1.000, 141, 4, 2.050, 115.200, 27, 4, 1.050, 1.200, 30, 2,175). Também conferidos: o float 19,9 × 3, o 2⁵³+1, a média de 218,95 e os epochs 1796083200 e 1797850800. O único epoch errado é o do item 5.
- Pontos marcados como incertos que estão **corretos** como escritos: 400 vs 422 (apresentado como convenção do curso; a GitHub usa 422 e a Stripe usa 400); valor novo de enum como quebra; 422/409/400 do rascunho do Idempotency-Key (versão -09, confirmada); formato `@epoch` da Deprecation (RFC 9745) e data HTTP do Sunset (RFC 8594), além da regra "Sunset não antes de Deprecation"; 202 com Location (o curso diz "comumente", o que está certo, porque a RFC 9110 só pede que o corpo aponte um monitor de status); tolerância de 5 min e nova assinatura a cada reentrega na Stripe; reentregas da Stripe por até 3 dias (o curso não afirma prazo errado); `X-Hub-Signature-256: sha256=` e GUID constante na reentrega do GitHub; rotação de refresh token (com o ajuste do item 10).
