# Cat Hotel Review: One Line, No Mercy

[![make.fun](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![rank](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/nelsenwiliam/makefun-cat-hotel-review/rank.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![reward](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/nelsenwiliam/makefun-cat-hotel-review/reward.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)

Entry for the [Cat Hotel Review: One Line, No Mercy](https://make.fun/c/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6) bounty on [make.fun](https://make.fun).

One line, written in a cat's voice, reviewing its human the way a guest
reviews a hotel stay: the food, the bed, the staff and the service, with
the joke carried inside that one line.

> The food is Michelin, the bed is a warm laptop, and the staff insists on paying rent — for a house I clearly own.

## How it works

`main.py` is pure Python standard library, fully deterministic — no
network, no randomness, no clock. It writes the single review line to
`entry.txt` in the output directory, trying in order:

1. `$MAKEFUN_OUTPUT_DIR` (the make.fun program/v1 harness),
2. `/output` (the sandbox default),
3. `out/` (local runs, relative to the working directory).

Before writing, it validates the line against the competition gate:
exactly one line, 1 to 159 characters, not only whitespace.

## Run

```sh
python3 main.py
```

With the harness variable set, the entry lands where the grader looks:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-hotel-out python3 main.py
cat /tmp/cat-hotel-out/entry.txt
```

## Candidates considered

Ten lines were written and judged against the judge brief (funniest,
freshest, unmistakably feline, the human as the hotel/staff, every word
earning its place). The winner rates food, bed and staff in one breath
and lands on an ownership inversion; the rest lost on freshness or
coverage:

1. *I rated the food five stars and the staff zero: he vacuumed my sunbeam and called it "cleaning."* — fresh complaint, but no bed.
2. *The food is Michelin, the bed is a warm laptop, and the staff insists on paying rent — for a house I clearly own.* — **chosen.**
3. *Five stars for the heated blanket, one for the doorman, who let a vet in and called it "a check-up."* — vet joke is well-trodden.
4. *The kitchen is superb, the bed is mine, and the concierge keeps leaving the house for eight hours like I won't notice.* — solid, but the 8-hour absence is a familiar angle.
5. *Room service is slow, the mattress is lumpy with a snoring man in it, but the heating vent is five stars.* — funny image, weak punch.
6. *The minibar is a bowl on the floor, the spa is a sunbeam, and the manager keeps asking me to stop sitting on his laptop.* — laptop-sitting is a known cliche.
7. *Breakfast was late, the bed was occupied by staff, and the bellhop shed on my favourite chair — still, the windowsill view is unmatched.* — too long, punch diluted.
8. *Food arrives on a schedule I did not approve, the bed has a human in it, and checkout is never — I live here, apparently, as a guest.* — meandering setup.
9. *Five stars for the food, one star for the staff: he looked me in the eye, said "no," and expected me to respect it.* — good voice, but only two departments.
10. *The food is five stars, the bed is mine, the staff is adequate, and the checkout desk has never once asked me to leave — suspicious.* — punch lands soft.

## License

MIT — see [LICENSE](LICENSE).
