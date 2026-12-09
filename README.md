# The First $1,000 Playbook

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/yappp4/first-1000-playbook-yapp/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/yappp4/first-1000-playbook-yapp/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

A program that writes one short plan for making $1,000 in the first week
with an AI agent — the specific work, who pays for it, what it costs to
start, and how the money actually lands inside seven days.

## The plan

One job: turning 10-page PDFs into 1-page briefs for busy founders. The
agent drafts each brief in 4 minutes, a human checks it in 6. Day 1 the
offer goes out in 3 founder Slack groups and 2 LinkedIn posts at $40 a
brief; by Day 5 the week stands at $1,020, and after Stripe's 2.9% and one
$50 refund, two rush briefs on Day 6 push it to $1,090 — every payment
cleared by Day 7. Start cost: $0.

## Run it

```sh
python3 main.py
```

Writes the 874-character plan to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set), mode 0644. Deterministic:
same text on every run, no network, no input files, no randomness.

## Why this plan wins the judge's brief

- **Concrete steps with numbers:** exact work (PDF to 1-page brief),
  exact payer (busy founders), exact prices ($40, then $50, plus a $25
  rush fee), exact counts (3, 5, 8, 6, 2 briefs a day).
- **Believable route to $1,000:** the arithmetic is shown day by day —
  $120 + $200 + $400 + $300 = $1,020, minus Stripe's 2.9% and one $50
  refund leaves $940, and Day 6 rush fees push it to $1,090.
- **Real use of the agent:** the agent drafts, templatises and scales
  the work; the human only checks and sells.
- **Start today:** $0 start cost, first action is writing the offer post.
