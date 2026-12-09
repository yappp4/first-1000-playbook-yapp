"""The First $1,000 Playbook — make.fun entry (program/v1).

Writes one short plan (<=900 characters) to /output/entry.txt:
how someone makes $1,000 in the first week with an AI agent.
The plan is a fixed, hand-written text: the program's job is to
emit it deterministically, exactly as written, with no network,
no randomness and no input files.
"""

import os
import stat
from pathlib import Path

# The playbook. 874 characters: concrete work (PDF -> 1-page brief),
# exact payer (busy founders), exact start cost ($0), exact day-by-day
# arithmetic with fees and one refund allowed for.
PLAYBOOK = (
    "Day 1: pick one job, turning 10-page PDFs into 1-page briefs for busy founders. "
    "Your agent drafts each brief in 4 minutes and you check it in 6. "
    "Charge $40 a brief and post the offer in 3 founder Slack groups plus 2 LinkedIn posts before noon. "
    "Day 2: 3 founders pay $120 through Stripe and the money lands in 2 days. "
    "Day 3: your agent reuses the best brief as a template and clears 5 briefs, $200 more. "
    "Day 4: raise the price to $50 and clear 8 briefs, $400 more. "
    "Day 5: clear 6 briefs, $300 more, and the week stands at $1,020. "
    "Stripe takes 2.9% and 1 founder asks for a $50 refund, leaving $940. "
    "Day 6: 2 rush briefs at $50 plus a $25 rush fee each land $150, pushing the week to $1,090. "
    "Day 7: every payment has cleared into your bank. "
    "Start cost is $0: the agent runs on a free trial and Stripe charges nothing until you are paid. "
    "First action: write the offer post now."
)

MAX_CHARS = 900


def output_dir() -> Path:
    """Resolve the output directory from the environment, never cwd.

    The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented
    default. The directory itself is never chmodded, only the file
    written inside it.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    text = PLAYBOOK
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"playbook is {len(text)} chars, must be 1..{MAX_CHARS}")
    if not text.strip():
        raise SystemExit("playbook is blank")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Round-trip guard: what the grader reads must be exactly what we wrote.
    if target.read_text(encoding="utf-8") != text:
        raise SystemExit("round-trip mismatch on entry.txt")
    print(f"wrote {target} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
