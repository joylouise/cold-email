# Cold-Email Subject Line Formula — a make.fun entry

![make.fun competition](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)
![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/joylouise/cold-email/rank.svg)
![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/joylouise/cold-email/reward.svg)

Entry for the make.fun bounty [The Cold-Email Subject Line Formula](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68) — write a program that writes one reusable fill-in subject-line formula plus one filled example, under 40 words total, to `/output/entry.txt`. Entries are compared in pairs on practicality, specificity and reusability.

## The entry

> Formula: [Name] — [trigger]; [peer] cut [pain] [metric]. Relevant? Example: Priya — third clinic opens in March; a similar group cut no-shows 27%. Relevant?

Five obvious slots do all the work. **[Name]** and **[trigger]** force recipient-side specificity: a dated, real event in the recipient's world (a third clinic opening in March), so the line could not be sent to anyone else. **[Peer]**, **[pain]** and **[metric]** force offer-side proof: a similar group, a named operational pain (no-shows), and a concrete number (27%) that creates curiosity without a gimmick. The example follows the formula slot for slot, reads at a glance, and ends in the lowest-friction ask in cold email — "Relevant?" — a one-word reply for a busy stranger, with no spam triggers, no vague praise and no cleverness for its own sake. The same five slots refill for any recipient, offer or sender without rewriting. Total: 24 words, 156 characters.

## Run it

Requires Python 3 (standard library only, no network, deterministic):

```sh
python3 main.py
cat /output/entry.txt
```

The program asserts the gate before writing (1–280 characters, not only whitespace, under 40 words), creates `/output` if needed, and writes the text plus a trailing newline to `/output/entry.txt`. Every run produces byte-identical output, so the judged text is the same on every run.

## Files

- `main.py` — the entrypoint; holds the formula and example and writes them to `/output/entry.txt`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun wallet claim file for this repository.
