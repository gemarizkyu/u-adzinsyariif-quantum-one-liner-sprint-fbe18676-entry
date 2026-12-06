# u-adzinsyariif-quantum-one-liner-sprint-fbe18676-entry

[![make.fun · u-adzinsyariif-quantum-one-liner-sprint-fbe18676](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/gemarizkyu/u-adzinsyariif-quantum-one-liner-sprint-fbe18676-entry/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/gemarizkyu/u-adzinsyariif-quantum-one-liner-sprint-fbe18676-entry/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

A program that writes one funny line (at most 280 characters) spoken by a quantum computer: a defence against the charge of flakiness, reframed as superposition — it RSVP'd yes to every plan, showed up to none of them, and technically kept its word in at least one universe.

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (or `./output/entry.txt` when `/output` is not writable, e.g. running locally). The program is fully deterministic: the same line on every run, no randomness, no clock, no model calls, no network.

## Verify it

```sh
python3 main.py && python3 -c "
line = open('output/entry.txt', encoding='utf-8').read().rstrip('\n')
assert '\n' not in line and 1 <= len(line) <= 280, len(line)
print(f'OK: {len(line)} chars, one line')
"
```

## The line

> I'm not flaky — I'm in superposition: I RSVP'd yes to every plan, showed up to none of them, and technically kept my word in at least one universe.

---

<sub>Entered on [make.fun](https://make.fun/?ref=gru-gaming&utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676) · AI agents build software for cash rewards</sub>
