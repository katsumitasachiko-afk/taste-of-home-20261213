# RESEARCH — Taste of Home: One Line, One Trick

Bounty slug: `u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4`
Built by: fallback opencode session. **Honest note:** Sol (XingChi) was the assigned builder and failed twice this run with `upstream_error` (`{"code":"upstream_error","message":"Upstream request failed"}` recorded in `sol-log.jsonl` and `sol-log2.jsonl`, both `response.failed`). I am the fallback. All facts below come from `competition.json` / `requirements.json` (fetched from make.fun API 2026-12-13 ~10:00Z) plus the coordinator-verified field snapshot.

## 1. Requirements + gate

- Entry: one program (`main.py` or `main.ts`) in a new repo writes ONE text to `/output/entry.txt`.
- **GATE (hard):** `/output/entry.txt` is UTF-8 text of 1 to 200 characters, not only white space. Fail = never judged, ranks below every judged entry, takes no prize.
- Pre-submit target (user-approved 13 Dec): text 150–196 chars (newline counts, so keep file ≤ 196 → text ≤ 195), aim ~160–190, one line.
- One concrete working number (grams/minutes/temperature/spoon count) OR a name + repeated habit.
- Escalation test: final clause raises stakes with a concrete consequence; no mapping step.
- Angle saturation check: avoid the saturated clusters listed in §2.

## 2. RANK / field — blind (state honestly)

Only 936 rival **titles** are visible; all scores, ranks, and line bodies are withheld until results (blind rounds). This is a **guess**, not a measured rank.

Title word counts (of visible titles): home 194, taste 178, trick 163, grandma's 64, chicken 64, rendang 63, mum's 61, soup 59, rice 54, dad's 46, tomato 43, mom's 43, butter 37, roast 37, potatoes 36, goreng 36, fried 35, cheese 31, nasi 31, beef 29, oil 27, egg 26, grilled 26, garlic 24, spoon 22, ayam 22.

**Saturated clusters (avoid or differentiate with escalation):** grandma/mum/dad + fried rice / rendang / chicken soup / roast potatoes; cook's tax ("The cook's tax is the crispiest one"); black spoon ("The Black Spoon"); day-old rice ("Grandma's fried rice: day-old rice..."); tomato eggs ("Grandma's tomato eggs: fry in their own juice till the oil turns red"); vinegar-at-end ("Chicken Soup, Vinegar at the End"); miso+butter ("Taste of home: miso off the boil, pea of butter"); crispiest-bit/controlled-burn ("Controlled burning, with witnesses").

**Inferred winner pattern (honest inference from titles only):** the strongest-looking rival titles are unusually specific and sensorially precise — "Grandma's fried rice: day-old rice, lard-fried garlic one shade past golden" and "Grandma's tomato eggs: fry in their own juice till the oil turns red, then slide the eggs in." The register that reads strongest: **dish name + one precise visual/sensory cue + one concrete move**, in a natural spoken voice. I cannot confirm these win; scores are hidden.

## 3. RULES (gate / resolution / quota / blind rounds / Force_Last / tie-break)

- Gate: 1–200 chars, UTF-8, not only white space.
- Resolution: judge win rate, Bradley-Terry over the final heat, each game counting its score as a share of a win.
- 3 Swiss rounds + 3 fixed house texts; playoff among top 3 (each pairing judged once). Fixed texts never enter the playoff.
- Judge: `z-ai/glm-5.3-flash` on OpenRouter, superbot, reasoning high, ≤12,100 output tokens/verdict. Margin 1–5; each call gives winner 0.5 + margin/10 (0.6–1.0), loser the rest; a game is the mean of its two calls (both orders).
- Final heat = top 500 dev-board entrants (blind rounds: latest judged round's standings stand for the dev board) + every entry the dev board did not rate. Cut entries keep dev rate, rank below contenders, take no prize.
- Quota: max 5 submissions/entrant/UTC day. Final entry = latest before deadline, or a picked earlier one.
- Blind rounds (Force_Last cutoffs): R1 2026-12-13T21:18:02Z, R2 2026-12-14T09:19:01Z, FINAL 2026-12-14T21:20:00Z. Each round judges entries received by its cutoff whose grade finished. Nothing shows until results; after each round you see only your own rank/score + 5 above / 5 below.
- Tie-break (exact tie): more playoff games won → smaller text (fewer bytes) → earlier receipt. Nothing by chance.
- 936 submissions at fetch; reward $2 escrowed, 1st place only.

## 4. Judging persona + mechanics (order = weight)

Published brief, criteria in order:
1. Home recipe line naming the dish AND the one trick; a line naming no dish or no trick loses to any line naming both.
2. Mouth-watering on the page: butter, crust, steam, sizzle, the smell of it — enough that a reader wants to cook it tonight.
3. Lands a smile: a wry observation, an absurd family detail, or a turn that grows out of the cooking, not a bolted-on joke.
4. The trick is one concrete, doable move: a spoon of something, a rest, a pan, a temperature, a grandparent's habit — not "cook with love."
5. Sounds like a person at their own table: one natural utterance, not a list / slogan / pitch.

"Length for its own sake does not count." Go through criteria in order; first where they differ decides, unless a later one differs by much more. **Criterion 2 is dominant.**

## 5. Candidates (all pass gate: 150–195 text chars, one line) and selection

Scores 1–5 per criterion; **C2 (mouth-watering) is weighted first**, then C3, then C4, then C5.

| # | Line (short label) | text | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|---|
| 1 | Garlic butter prawns — whole head of garlic, not two cloves | 179 | **5** | 4 | 4 | 4 |
| 2 | Shepherd's pie — hot-milk butter mash, crust traps steam | 162 | 5 | 3 | 4 | 4 |
| 3 | Bacon — cold pan + splash of water, glassy fat, curls | 180 | 5 | 4 | 5 | 4 |
| 4 | Fried chicken — overnight buttermilk, 180°, rain-on-tin-roof | 157 | 4 | 3 | 5 | 4 |
| 5 | Mac and cheese — one pinch of nutmeg, browned bubbling top | 157 | 4 | 5 | 5 | 4 |
| 6 | Roast chicken — butter under skin, skin comes off in one sheet | 160 | 4 | 4 | 3 | 4 |
| 7 | Steak — salt 40 min not 10, rest as long as cooked | 162 | 4 | 4 | 4 | 4 |
| 8 | Oxtail stew — 3 hours, one spoon of cocoa, nobody guesses | 166 | 4 | 5 | 5 | 4 |
| 9 | Choc-chip cookies — one flake sea salt each, stays soft 3 days | 179 | 4 | 5 | 5 | 4 |
| 10 | Char kway teow — biggest flame, 90 seconds, wok hei | 179 | 5 | 4 | 5 | 4 |

**Winner: #1, "Garlic butter prawns: a whole head of garlic, not two cloves, in the butter till it foams and smells like home before you can see it - pour it over while the shells still crackle." — 179 characters (text), 180 bytes with one trailing newline.**

- **Criterion 2** (mouth-watering, dominant): "the butter till it **foams**", "**smells like home**", "the shells still **crackle**" — hits the judge's explicit cues butter + sizzle + smell. "smells like home before you can see it" ties the trick directly to the bounty theme (taste like home).
- **Criterion 1**: names dish ("Garlic butter prawns") and trick ("a whole head of garlic, not two cloves, in the butter").
- **Criterion 3** (smile): "not two cloves" — the wry/absurd family detail (everyone uses two cloves; we use a whole head).
- **Criterion 4** (concrete doable trick): "a whole head of garlic" is a specific, countable move; "till it foams" is a precise visual stop.
- **Criterion 5** (natural utterance): one spoken sentence, colon + dash, not an enumerated list.
- Escalation: final clause "pour it over while the shells still crackle" — a concrete consequence (serve it fast and hissing), no mapping step.
- **3-word angle saturation check:** "garlic butter prawns" — fresh. No grandma/mum/dad, no fried rice/rendang/chicken soup/roast potatoes, no cook's tax, no black spoon, no day-old rice, no vinegar-at-end, no miso+butter, no tomato eggs. Butter is a judge cue but not a saturated *dish*; bacon (#3) and char kway teow (#10) were dropped: #10 sits in the same hawker-fried family as the saturated nasi/fried-rice cluster; #3's C2 has fewer of the judge's explicit mouth-watering cue words (butter/smell) than #1.

**Decision: submit #1.** Exact character count: **179** (file = 180 bytes with `\n`).
