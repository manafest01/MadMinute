# Mad Minute back end

This folder holds the online database work for Mad Minute. Right now it's on the `backend` branch, a side copy of the code,
so nothing here touches the live apps until it's merged into `main`.

**The rule that never breaks:** every app keeps working with no internet. The phone saves first; the database only
receives copies. If the back end is down, nobody loses a score.

Plan and glossary: the "Mad Minute + Supabase: Learn It, Build It" doc. How it's built: Claude builds each phase,
then walks Thomas through every part of the code until he can build it himself.

## Status

| Phase | What | Status |
|---|---|---|
| 0 | Supabase project + `results` table | Files ready, waiting on account setup |
| 1 | Finishing a quiz saves the score online | Not started |
| 2 | Offline first: save on phone, send when Wi-Fi returns | Not started |
| 3 | Logins + rules (techs see only their own rows) | Not started |
| 4 | Question bank moves into the database | Not started |
| 5 | Live manager crew view | Not started |
| 6 | First automation (daily question check, keep-awake ping) | Not started |

## Phase 0 setup (about 15 minutes, done once)

1. Go to supabase.com and sign up. Signing in with GitHub (account `manafest01`) is easiest. No credit card needed.
2. Click **New project**. Name it `madminute-dev`. Make a strong database password and save it in your
   password manager. Pick the region closest to Florida (East US, North Virginia). Leave the plan on **Free**.
3. Wait about 2 minutes while it sets up.
4. In the left menu open **SQL Editor**, then **New query**. Paste in all of `sql/001_results_table.sql` and press **Run**.
   It should say "Success. No rows returned."
5. Open **Table Editor**. You should see an empty table called `results`, with a lock icon showing RLS is on.
6. Open **Project Settings → API Keys**. Send Claude two things: the **Project URL** and the **Publishable key**
   (starts `sb_publishable_`). Those two are safe to share and safe to put in the app.

## Keys: what's safe

| Key | Starts with | Where it can go |
|---|---|---|
| Project URL | `https://….supabase.co` | Anywhere: the app, chats, GitHub |
| Publishable key | `sb_publishable_` | The app and GitHub. It can only do what the RLS rules allow |
| Secret key | `sb_secret_` | **Never** in the app, a chat or GitHub. Only in a `.env` file, which `.gitignore` keeps out of uploads |
| Database password | — | Your password manager only |

If a secret key ever leaks: Project Settings → API Keys → make a new secret key, then delete the old one.

## Free plan limits to know

- 2 active projects, 500 MB database per project, 50,000 monthly users.
- A free project that gets no database activity for a week **pauses itself**. Supabase emails a warning first.
  Before a demo, open the dashboard the day before. Phase 6 adds an automatic weekly ping.

## Files

| File | Does |
|---|---|
| `sql/001_results_table.sql` | Makes the `results` table (one row per finished quiz round), locked with RLS and no rules yet |
