-- 배우다스피치 · 모든 고객 반응 모으기
-- Supabase 화면 왼쪽 'SQL Editor' → New query → 이 글 전체를 붙여 넣고 Run.
-- 모으는 것은 4가지뿐이에요: 연습 이름 · 쉬움/할 만/어려움 · 어려운 이유 · 바로 앞 연습.
-- 이름 · 기기 정보 · 녹음 · 영상은 모으지 않아요.

-- 1) 반응을 쌓는 표
create table if not exists public.fb_events (
  id          bigint generated always as identity primary key,
  created_at  timestamptz not null default now(),
  prac        text not null check (char_length(prac) between 1 and 40),
  feel        text not null check (feel in ('e','m','h')),
  reason      text check (reason in ('b','w','s','x')),
  prev_prac   text check (char_length(prev_prac) <= 40),
  prev_reason text check (prev_reason in ('b','w','s','x')),
  app_v       text check (char_length(app_v) <= 10)
);

-- 2) 앱은 '넣기'만 할 수 있어요. 한 줄씩 읽거나 고치거나 지울 수는 없어요.
alter table public.fb_events enable row level security;
drop policy if exists "app_insert_only" on public.fb_events;
create policy "app_insert_only" on public.fb_events for insert to anon with check (true);
revoke all on table public.fb_events from anon, authenticated;
grant insert on table public.fb_events to anon;

-- 3) 앱이 읽을 수 있는 건 '모은 숫자'뿐이에요. 20건 넘게 쌓인 연습만 나와요.
create or replace function public.rec_stats()
returns json
language sql
security definer
set search_path = public
stable
as $$
  select json_build_object(
    'pair', (select coalesce(json_agg(t), '[]'::json) from (
        select prev_reason as r, prac as p, count(*) as n,
               count(*) filter (where feel in ('e','m')) as ok
        from fb_events
        where prev_reason is not null and created_at > now() - interval '180 days'
        group by 1, 2 having count(*) >= 20) t),
    'hard', (select coalesce(json_agg(t), '[]'::json) from (
        select prac as p, count(*) as n, count(*) filter (where feel = 'h') as h
        from fb_events
        where created_at > now() - interval '180 days'
        group by 1 having count(*) >= 20) t)
  );
$$;
revoke all on function public.rec_stats() from public;
grant execute on function public.rec_stats() to anon;

-- ─────────────────────────────────────────────────────────────
-- 4) 고객이 동의하고 보낸 의견 (67.0) · 서원만 볼 수 있어요
--    보는 곳: 왼쪽 'Table Editor' → opinions. 오른쪽 위 Export → CSV 로 받아 앱 의견함에 넣어요.
create table if not exists public.opinions (
  id          bigint generated always as identity primary key,
  created_at  timestamptz not null default now(),
  helped      smallint not null check (helped between 0 and 2),
  why         smallint not null check (why between 0 and 5),
  txt         text check (char_length(txt) <= 300),
  prac        text check (char_length(prac) <= 40),
  worry       text check (char_length(worry) <= 40),
  days        integer check (days between 0 and 9999),
  age         smallint check (age between 1 and 5),   -- 14살보다 어린 사람의 정보는 받지 않아요
  job         smallint check (job between 0 and 6),
  reply       text check (char_length(reply) <= 60),
  app_v       text check (char_length(app_v) <= 10)
);
-- 앱은 넣기만 할 수 있고, 읽기는 서원 계정으로만 돼요.
alter table public.opinions enable row level security;
drop policy if exists "opinion_insert_only" on public.opinions;
create policy "opinion_insert_only" on public.opinions for insert to anon with check (true);
revoke all on table public.opinions from anon, authenticated;
grant insert on table public.opinions to anon;

-- 5) 약속한 대로 지우기 · 한 달에 한 번 이 두 줄만 골라 Run
-- delete from public.opinions where created_at < now() - interval '1 year';
-- update public.opinions set reply = null where created_at < now() - interval '30 days';
