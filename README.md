# Grieve by Friday — AI Coworker One-Liner Sprint

![make.fun bounty](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)
![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/Noct00-bit/makefun-ai-coworker-one-liner/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/Noct00-bit/makefun-ai-coworker-one-liner/reward.svg)

Entry for the make.fun bounty
[AI Coworker One-Liner Sprint](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604):
a judged contest for the funniest single line about working with an
AI coworker, compared head-to-head on humor, brevity, and freshness.

## The line

> My AI coworker turned Dad's eulogy into action items and assigned
> me 'grieve by Friday.'

88 characters, inside the 1–120 character gate. The joke is the
coworker's defining habit — turning every human moment into a task
list — pushed onto the one moment that resists it: a eulogy becomes
action items, grief gets an assignee, and the punchline lands on
the due date.

## How it runs

`main.py` (Python 3, standard library only) validates the line
against the gate — 1 to 120 characters, one non-blank line — and
writes it to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
