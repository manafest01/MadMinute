-- Mad Minute back end · Phase 0 · the results table
-- Paste this whole file into Supabase: SQL Editor -> New query -> Run.
-- Safe to run twice: it skips anything that already exists.
--
-- Plain words:
--   A "table" is one spreadsheet tab in the online database.
--   One row = one finished quiz round from one phone.
--   "RLS" (row-level security) is the lock on the table. It is switched ON here
--   with NO rules yet, so for now the app can't read or write anything.
--   Phase 1 adds one rule: "a phone may add its own score".

create table if not exists public.results (
  id          bigint generated always as identity primary key, -- row number, made automatically
  created_at  timestamptz not null default now(),             -- when the row arrived
  app         text not null,      -- which app: 'auto', 'electrical', 'neta', 'dev', 'biology', 'music'
  pack        text not null,      -- subject id inside that app, e.g. 'electrical' or 'eet'
  topic       text,               -- topic name, e.g. 'Ohm''s & Watt''s Law'
  correct     int  not null check (correct >= 0),
  total       int  not null check (total > 0 and correct <= total),
  seconds     int  check (seconds >= 0),               -- time spent on the round
  device_id   text not null,      -- random id the phone makes for itself (until logins in Phase 3)
  user_id     uuid references auth.users (id) on delete set null, -- filled in once techs log in
  played_at   timestamptz not null                     -- when the quiz was finished on the phone
);

-- Speeds up "show me this week's scores for this person" (the crew view in Phase 5).
create index if not exists results_user_time   on public.results (user_id, played_at desc);
create index if not exists results_device_time on public.results (device_id, played_at desc);

-- The lock: on, with no rules yet.
alter table public.results enable row level security;

-- Supabase now hides new tables from the app until we open the door on purpose.
-- Open it a crack: the app may only ADD rows and READ rows, and only once RLS rules allow it.
-- No update or delete from phones, ever: a score can't be changed after it's sent.
grant select, insert on public.results to anon, authenticated;
