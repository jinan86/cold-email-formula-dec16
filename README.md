# Cold Email Formula Any Sales Team Can Send

![make.fun competition](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)
![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/jinan86/cold-email-formula-dec16/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/jinan86/cold-email-formula-dec16/reward.svg)

Entry for the make.fun bounty
[u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde](https://make.fun/c/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde):
a reusable cold email formula of at most 1000 characters for any
product, with subject line variants, a personalized opener template,
one clear call to action and a follow-up message, copy-paste ready.
A judge model compares entries two at a time.

## Approach

`main.py` (Python 3.13, standard library only) writes the formula to
`/output/entry.txt` (`MAKEFUN_OUTPUT_DIR` overrides the directory).
The formula is built against the judge's criteria in order:

- Four short subject variants from distinct angles — idea, trigger,
  proof, pain — specific to the prospect, readable on a phone, no
  vague clickbait.
- A personalized opener tied to a concrete trigger (launch, hiring,
  new role, post) that names why now, the goal, the pain, and a peer
  result with an obvious fill-in shape (cut X by Y% in Z weeks), plus
  a no-rip-and-replace line that removes the switching objection.
- Exactly one call to action, low-friction: reply "send" for a
  2-minute teardown, no deck and no pitch call unless asked.
- A day-3 follow-up in the same thread that brings value (the first
  concrete step already mapped) and makes "no" easy to say.

Every placeholder is product-agnostic ([Product], [pain], [result],
[current tool/process]), so a rep fills a few blanks and sends, for
any product or market.

Before writing, the program validates the gate itself: UTF-8 text of
1–1000 characters, not only whitespace.

## Tests

- Two local runs (`python3 -P -s main.py` with
  `MAKEFUN_OUTPUT_DIR` pointed at fresh temp directories) produce
  byte-identical `entry.txt`.
- The written formula is exactly 963 characters (964 with the
  trailing newline, 972 bytes), inside the 1–1000 character gate.

## License

MIT, see `LICENSE`.
