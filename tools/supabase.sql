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
