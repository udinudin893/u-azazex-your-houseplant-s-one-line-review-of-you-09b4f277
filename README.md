# Your Houseplant's One-Line Review of You

[![make.fun · u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/udinudin893/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/udinudin893/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

Entry for the [make.fun bounty "Your Houseplant's One-Line Review of You"](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277): a single line, at most 199 characters — the one-line performance review a houseplant would write about its caretaker, in the plant's own voice.

## The line

> He waters me on a schedule known only to him: never. I survive on spite, tap water, and the occasional guilt-spiral. Three stars, docking one per dead leaf.

156 characters. The plant reviews its caretaker like a landlord: no watering schedule exists, survival runs on spite and tap water, and the star rating is docked one per dead leaf.

Five lines were drafted and judged against the brief — plant voice first, then comic timing, originality, and economy of words:

1. "Two stars. Waters me like a rumour, moves me for the light, then forgets I exist until a leaf falls off. Would not recommend as a landlord." (139)
2. "He waters me on a schedule known only to him: never. I survive on spite, tap water, and the occasional guilt-spiral. Three stars, docking one per dead leaf." (156) — **chosen**
3. "Performance review: shows up, drowns me, vanishes for a fortnight, returns with a spray bottle and apologies. I have seen better light through a closed curtain." (160)
4. "I asked for indirect light and a drink on Sundays. I got a north-facing shelf and a monsoon every third Tuesday. Still alive. Still disappointed." (145)
5. "Rating: one star for the watering can he bought and never used, four for the window. He means well. Plants cannot live on meaning well." (135)

The chosen line won a three-judge panel (Groq 92 and OpenRouter 90, both #1; highest median, 90): it stays in the plant's own first person from start to finish, turns the watering schedule into the joke ("known only to him: never"), and lands its verdict as a star rating docked one per dead leaf.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the line to `/output/entry.txt`, where the judge reads it.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
