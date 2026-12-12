# Build Brief — It Works on My Machine: One Line Excuse

Slug: `u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016`
Kit: single-level, `~/workspace/makefun/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016-kit/`
CLI: `~/workspace/makefun/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016-kit/cli/makefun.mjs`

## Contract from RULES.txt

- One line, at most 200 characters: the excuse right after "it works on my
  machine" when it fails in production, in a demo, or on anyone else's machine.
- Deliverable: a program (`main.py`) that writes one text to
  `/output/entry.txt`. Gate: UTF-8 text of 1–200 characters, not only
  whitespace.
- A specific confession beats a generic one: name the exact thing that
  differed, the exact hour it broke, the exact person watching.

## Judge criteria (in priority order)

1. Is a one-line excuse after "it works on my machine" when the thing fails
   everywhere else; anything that is not such an excuse loses to any that is.
2. Humour lands in one read, no second pass needed.
3. Names the exact thing that differed (cache, timezone, undocumented env
   var, double click, …) — specific, not a generic bug joke.
4. Names the exact hour it broke or the exact person watching — a concrete
   detail that makes the failure feel real.
5. Sounds like the sentence every reader has said after a green local test —
   relatable.
Length for its own sake does not count.

## 20 candidates (distinct premises/angles)

1. Uncommitted file — "It works on my machine — fix-login-FINAL.js lived only on my laptop, uncommitted since Tuesday, so production met it for the first time at the 9:02 CEO demo."
2. .env.example copied to prod — "It works on my machine — my .env had the real key, production copied .env.example, and at 3:04 a.m. our CEO watched it log in as YOUR_KEY_HERE."
3. Feature flag for one email — "It works on my machine — the feature flag was enabled for exactly one email address on Earth, mine, so the CEO demoed the old app at 9:02."
4. Localhost, literally — "It works on my machine — literally: the API URL was 127.0.0.1, so at the 9:02 CEO demo production spent ten minutes calling itself."
5. Double-click — "It works on my machine — I only ever clicked Pay once, like a coward; our first customer double-clicked at 9:02 and bought the same chair twice."
6. Case-insensitive filesystem — "It works on my machine — my Mac forgave User.js versus user.js; Linux production, in front of the CEO at 9:01, did not."
7. Browser cache — "It works on my machine — my browser was still showing Tuesday's cached build; the CEO's fresh laptop got today's at 9:02."
8. Tested as admin — "It works on my machine — I tested as admin, so the first real user at 9:02 was politely forbidden from using the app we'd just launched for them."
9. Three test users vs scale — "It works on my machine — my database had three polite test users; production introduced two million strangers at 9:02, starting with the CEO."
10. Timezone / date line — "It works on my machine — my laptop thought it was still Feb 28; production crossed into Mar 1 at midnight and expired every session in front of on-call."
11. Hardcoded home path — "It works on my machine — the invoice template lived at C:\\Users\\me\\Desktop\\final2.html, a path production has never heard of, as the CEO learned at 9:02."
12. Globally installed package — "It works on my machine — Pillow was installed globally on my laptop since 2023; it just never made it into requirements.txt before the 9:02 deploy."
13. Laptop clock drift — "It works on my machine — my laptop clock runs five minutes slow, so my login token was the only one on Earth that hadn't expired at 9:02."
14. CORS allowlist — "It works on my machine — CORS allowed exactly one origin, localhost:3000, so the CEO's browser at 9:02 was treated as a hostile foreign power."
15. Seeded user id 1 — "It works on my machine — the profile page assumed you were user id 1, who was me, until our second-ever signup arrived during the CEO demo."
16. IP whitelist / VPN — "It works on my machine — the database trusted my office IP; the CEO demoing from home Wi-Fi at 9:02 was, security-wise, a stranger."
17. Demo click order — "It works on my machine — I always clicked Back before Save in rehearsal; the first customer clicked Save first and deleted her own draft at 9:02."
18. Trailing space in env var — "It works on my machine — production's API key had one trailing space, so at 3:04 a.m. every request was rejected for being almost correct."
19. Pagination never tested — "It works on my machine — the list page loaded all twelve local rows instantly; production's two million rows arrived at the 9:02 demo together."
20. Node version gap — "It works on my machine — my laptop runs Node 22 and production runs Node 16, which met my syntax at 9:02 and filed a formal complaint."

## Pairwise elimination (head-to-head)

Round 1 (20 → 10), adjacent-theme pairs, judged on criteria 1–5 in order:
1>11 (cleaner story, no path clutter), 2>18 (placeholder punchline beats a
space), 3>8 (exact mechanism beats role vagueness), 4>14 (title wordplay
beats CORS jargon), 5>17 (voice + concrete chair), 6>20 (dryer, shorter),
7>13 (Tuesday/today contrast lands faster), 9>19 (polite/strangers image),
10>16 (midnight expiry is a real failure, not just access), 12>15 (named
file requirements.txt is more exact).

Round 2 (10 → 5):
1>7 (uncommitted file is a confession; cache is the brief's own example),
2>12 (YOUR_KEY_HERE is a stronger final image than a missing package),
3>9 (one-email flag names the exact difference; scale is vaguer),
4>6 (literally/calling itself is funnier in one read than case-sensitivity),
5>10 (double-click chair is concrete; timezone needs a second pass).

Final pool (1, 2, 3, 4, 5), every pair compared:
- 1 beats 2: equally specific, but 1 is the more universal confession and
  its mechanism is not one of the brief's listed examples (env var), so it
  reads fresher against a field full of env/cache/timezone lines.
- 1 beats 3: both exact; 1 ends on a twist (production "met" the file),
  3 ends on a plain consequence (old app).
- 1 beats 4: 4's wordplay is sharp, but 127.0.0.1 in production is
  technically muddy to an on-call judge; 1's failure is airtight.
- 1 beats 5: 5 has the best voice, but double-click is a brief-listed
  example and less "sentence every reader has said" than an uncommitted file.
- Runner-up order: 2 beats 3, 4, 5 (placeholder punchline + 3:04 a.m. +
  CEO watching is the densest specificity); 3 beats 4, 5; 5 beats 4.

Winner: candidate 1. Runner-up: candidate 2.

## Quality Gate scores (1–5 per judge criterion)

Winner (candidate 1):
- C1 excuse after the phrase: 5 — opens with the phrase, failure elsewhere.
- C2 humour in one read: 4 — dry twist, lands without a second pass.
- C3 exact differing thing: 5 — a named file, uncommitted since Tuesday.
- C4 exact hour / person: 5 — 9:02, CEO demo.
- C5 relatable: 5 — every developer has shipped the uncommitted file.
Total: 24/25. Three-second test: pass (one image, one twist).
Freshness test: pass (mechanism not among the brief's examples; the
filename `fix-login-FINAL.js` and "met it for the first time" are specific).

Runner-up (candidate 2):
- C1: 5, C2: 5 (YOUR_KEY_HERE), C3: 5 (.env vs .env.example),
  C4: 5 (3:04 a.m., CEO), C5: 3 (copying .env.example to prod is a
  narrower confession, and env vars are the brief's own example).
Total: 23/25. Three-second test: pass. Freshness: borderline — strong
line, crowded premise.

Gate verdict: winner 24/25 ≥ 20, passes both tests — write the entry.

## Winning line (verified)

> It works on my machine — fix-login-FINAL.js lived only on my laptop, uncommitted since Tuesday, so production met it for the first time at the 9:02 CEO demo.

Character count: 157 / 200 (verified with Python `len()`; see verification
run in session). One line, no trailing newline in `/output/entry.txt`.
