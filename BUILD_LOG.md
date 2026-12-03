# BUILD_LOG — Sell a Comb to a Bald Man in One Line

- 3 Des 2026 ~23:35 WIB (fresh worker run, post-opening): bounty opened
  3 Des 2026 16:13:33Z (23:13 WIB), closes 5 Des 2026 14:00Z
  (21:00 WIB). Prize $2 total, 10 paid places (1st $0.62). Free entry.
  155 submissions already; blind rounds, R1 cutoff 4 Des 07:29:02Z.
- No pre-opening build existed. All files in this repo were authored
  fresh in this post-opening session.
- Kit downloaded fresh for this slug 3 Des 23:35 WIB; all 8 files in
  kit.json verified against their sha256 (ALL OK). Bundle sha256
  f1da6b130da6435862b67bb94b8163a21a31692778b33cded385d90a4ad29e8b
  matches the escrow's rules_sha256.
- Task (RULES.txt): one sales line, at most 199 characters, selling
  something absurd to the person who needs it least. It must work as
  a pitch — name the thing, give a price, a reason or a nudge — with
  the humour coming from the mismatch, not a bolted-on punchline.
  Judge weighs conviction first, then comic timing, then originality,
  then economy of words. Program writes the line to
  `/output/entry.txt`; valid = UTF-8 text, 1–199 chars, not only
  whitespace.

## Candidates (all fresh, authored in this session)

1. (123 chars) "For $4.99, this comb styles the hair you don't have,
   massages the scalp you do, and polishes your shine to a mirror
   finish." — CHOSEN. A real pitch: price + three reasons, and the
   turn is the mismatch itself — it styles hair that isn't there,
   massages the scalp that is. Parallel "you don't have / you do"
   gives the comic timing; nothing wasted.
2. (136 chars) "Only $4.99 — this comb parts the wind, massages your
   scalp, and keeps your shine so polished strangers ask where you
   get your hair done." — good third beat, but "parts the wind" is a
   weaker first image than styling hair that doesn't exist.
3. (132 chars) "Sir, for $3.99 this comb parts what little you have,
   massages the rest, and keeps your shine so polished it outshines
   men with hair." — the "what little you have" hedge softens the
   pitch; the chosen line commits harder to the bit.
4. (102 chars) "This comb is $5, guaranteed to part your hair so
   neatly the mirror will swear you grew some overnight." — one
   image, no second beat; economy is good but conviction is thinner.
5. (148 chars) "Sir, this comb is only $5 — one stroke parts the
   breeze, massages the scalp, and keeps your shine better groomed
   than any head of hair in this room." — solid, but "better groomed
   than any head of hair" over-explains the joke.
6. (127 chars) "For $4.99, this comb finds the hair you lost, parts
   it perfectly, and massages your scalp until it grows back out of
   gratitude." — the "grows back" payoff is a fantasy, not a pitch;
   a salesman shouldn't promise hair regrowth.

## Final line

"For $4.99, this comb styles the hair you don't have, massages the
scalp you do, and polishes your shine to a mirror finish."
(123 characters, single line, original.)

## main.py

- stdlib-only, deterministic, self-checks (1–199 chars, single line,
  not only whitespace, no leading/trailing whitespace, byte-identical
  round-trip), writes to `$MAKEFUN_OUTPUT_DIR/entry.txt`, chmod 0644
  on the file only (never on `/output` itself).
- Local run: `MAKEFUN_OUTPUT_DIR=/tmp/sellcomb-out python3 main.py`
  passes; output verified 123 characters, one line, mode 0644.
- Files: `main.py`, `README.md`, `BUILD_LOG.md`, `LICENSE` (MIT),
  `owner.json` and `.makefun/owner.json` (wallet
  `8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K` — the `.makefun/`
  copy is what the kit's `repo_owner` check asks for).
- Bundle + submit NOT done by this worker — handled top-level after
  this run, per the task brief.
