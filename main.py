#!/usr/bin/env python3
"""Write the reusable cold email formula entry.

Design, against the judge's criteria in order: four short subject
variants from distinct angles (idea, trigger, proof, pain) with no
clickbait; a two-sentence opener a rep personalizes in seconds via
obvious placeholders (trigger, company, peer, result); one single
low-friction call to action (reply "send"); and a day-3 follow-up
that bumps the thread and makes "no" easy. Every placeholder is
product-agnostic, so the same formula carries to any product.
"""

import os

ENTRY = """SUBJECT (pick one):
1. Quick idea for [Company]'s [team]
2. Saw [trigger] — congrats, [FirstName]
3. How [peer] got [result]
4. [Pain] at [Company]?

Hi [FirstName],

Saw [trigger: launch/hiring/new role/post] at [Company] — that's usually when [pain] gets worse before it gets better. Most [role]s I talk to want [goal] but lose hours to [pain]. [Product] helps teams like [peer/customer] [specific result: cut X by Y% in Z weeks] without [usual cost/effort]. No rip-and-replace: it plugs into [current tool/process], so your team keeps [existing workflow].

Reply "send" and I'll share a 2-minute teardown of the exact steps for [Company] — no deck, and no pitch call unless you ask.

Thanks,
[YourName]
[Title], [Product]

FOLLOW-UP (day 3, same thread):
[FirstName], floating this up. I mapped the first step for [Company]: [one concrete step]. Want me to send the rest of the 2-minute teardown, or is [pain] handled for now? Either answer helps. — [YourName]"""


def validate(entry: str) -> None:
    """Enforce the gate: UTF-8 text of 1-1000 chars, not only whitespace."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
