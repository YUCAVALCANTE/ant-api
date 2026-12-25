-- Ant.api: tabela do progresso na nuvem, no mesmo projeto Supabase dos outros jogos da Code Fauna
-- (a conta é a mesma; cada jogo guarda o próprio progresso numa tabela).
-- Rode no SQL Editor do Supabase (New query -> cole -> Run). Pode rodar de novo sem problema.

------------------------------------------------------------------------------------------
-- 1. Progresso de quem entra com Google, GitHub ou Microsoft (cada pessoa só lê e grava a própria linha)
------------------------------------------------------------------------------------------
create table if not exists public.progresso_api (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  dados      jsonb not null default '{}'::jsonb,
  atualizado timestamptz not null default now()
);
-- limite de tamanho: o progresso das missões, com previsões, erros recentes e revisão, cabe com folga em 200 KB
alter table public.progresso_api drop constraint if exists progresso_api_tamanho;
alter table public.progresso_api add constraint progresso_api_tamanho check (pg_column_size(dados) < 200000);

-- o projeto não dá permissão automática a tabela nova: o grant é explícito, além das regras de linha
grant select, insert, update, delete on public.progresso_api to authenticated;
alter table public.progresso_api enable row level security;

drop policy if exists "ler o proprio progresso" on public.progresso_api;
create policy "ler o proprio progresso" on public.progresso_api
  for select to authenticated using (auth.uid() = user_id);
drop policy if exists "criar o proprio progresso" on public.progresso_api;
create policy "criar o proprio progresso" on public.progresso_api
  for insert to authenticated with check (auth.uid() = user_id);
drop policy if exists "atualizar o proprio progresso" on public.progresso_api;
create policy "atualizar o proprio progresso" on public.progresso_api
  for update to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);
drop policy if exists "apagar o proprio progresso" on public.progresso_api;
create policy "apagar o proprio progresso" on public.progresso_api
  for delete to authenticated using (auth.uid() = user_id);

------------------------------------------------------------------------------------------
-- 2. Apagar a própria conta: a mesma função dos outros jogos (idêntica, pode rodar de novo).
--    O progresso de todos os jogos e os certificados somem junto (on delete cascade).
------------------------------------------------------------------------------------------
create or replace function public.apagar_minha_conta()
returns void language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then
    raise exception 'é preciso estar logado';
  end if;
  delete from auth.users where id = auth.uid();
end;
$$;
revoke all on function public.apagar_minha_conta() from public, anon;
grant execute on function public.apagar_minha_conta() to authenticated;

------------------------------------------------------------------------------------------
-- 3. Certificado com código (base comum do hub, docs/certificados.md). As tabelas e funções já existem
--    (code-fauna-tudo.sql). O Ant.api guarda as missões como objeto { id: { concluida: true, ... } }
--    em dados.missoes; o curso fecha com as 36 missões e o projeto final aprovado (nota mínima 80), que entra em
--    dados.missoes como "projeto-final": { concluida: true, nota }. Mínimo = 36 + 1 = 37.
--    Missão pulada no "Já sei um pouco" não conta: precisa ser jogada (concluida = true).
------------------------------------------------------------------------------------------
-- O check de certificado_cursos.tabela só aceita tabelas conhecidas. A lista é refeita somando progresso_api
-- às tabelas já cadastradas, para nunca derrubar a linha de outro jogo.
do $$
declare lista text;
begin
  select string_agg(quote_literal(t), ', ' order by t) into lista from (
    select 'progresso_api' as t
    union select tabela from public.certificado_cursos) x;
  alter table public.certificado_cursos drop constraint if exists certificado_cursos_tabela_check;
  execute format('alter table public.certificado_cursos add constraint certificado_cursos_tabela_check check (tabela in (%s))', lista);
end $$;
insert into public.certificado_cursos (jogo, sigla, curso_pt, curso_en, tabela, chave, campo_ok, minimo)
values ('api', 'ANT', 'Ant.api · Back-end e APIs', 'Ant.api · Back-end and APIs', 'progresso_api', 'missoes', 'concluida', 37)
on conflict (jogo) do update set sigla = excluded.sigla, curso_pt = excluded.curso_pt, curso_en = excluded.curso_en,
  tabela = excluded.tabela, chave = excluded.chave, campo_ok = excluded.campo_ok,
  -- rodar de novo nunca rebaixa um mínimo que já tenha subido
  minimo = greatest(public.certificado_cursos.minimo, excluded.minimo);

------------------------------------------------------------------------------------------
-- 4. Métricas anônimas: a tabela eventos (code-fauna-tudo.sql) passa a aceitar jogo = 'api', sem perder os
--    jogos que já gravam nela. Nunca se grava o que a pessoa digita, só eventos (missão aberta, etapa concluída).
------------------------------------------------------------------------------------------
do $$
declare lista text;
begin
  select string_agg(quote_literal(j), ', ' order by j) into lista from (
    select 'api' as j
    union select unnest(array['py', 'web', 'lab', 'rs', 'sql', 'flow', 'sec', 'net', 'sh', 'math', 'ux', 'stat', 'alg', 'sys', 'money', 'fin', 'sheet', 'bi',
                              'cicd', 'cloud', 'ino', 'chain', 'gov', 'geo', 'ml', 'dl'])
    -- e todos os jogos que a trava atual já aceita, mesmo sem eventos gravados
    union select (regexp_matches(coalesce((select pg_get_constraintdef(oid) from pg_constraint where conname = 'eventos_jogo' and conrelid = 'public.eventos'::regclass), ''), '''(\w+)''', 'g'))[1]
    union select distinct jogo from public.eventos) x;
  alter table public.eventos drop constraint if exists eventos_jogo;
  alter table public.eventos drop constraint if exists eventos_jogo_check;
  execute format('alter table public.eventos add constraint eventos_jogo check (jogo in (%s))', lista);
end $$;
