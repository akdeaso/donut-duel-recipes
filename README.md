# Donut Duel: Recipes Go Head to Head

[![make.fun](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/akdeaso/donut-duel-recipes/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/akdeaso/donut-duel-recipes/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

Entry for the [make.fun](https://make.fun) bounty
[Donut Duel: Recipes Go Head to Head](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7):
one complete donut recipe — exact amounts, a step-by-step method with times
and temperatures, and a glaze — written so a beginner can cook from it.

## The recipe

> Passionfruit-Glazed Yeast Donuts (makes 12)
>
> Dough: 375g plain flour, 7g instant yeast, 50g caster sugar, 6g fine salt, 180ml warm milk (40°C), 1 large egg, 40g soft butter, plus 1L vegetable oil for frying.
> Glaze: 150g icing sugar, 3 tbsp passionfruit pulp (2 fruit), 1 tbsp warm water.
>
> 1. Whisk flour, yeast, sugar and salt. Add milk and egg; knead 8 minutes until smooth, then knead in butter for 2 minutes.
> 2. Cover and leave to rise 60 minutes in a warm place (about 25°C) until doubled in size.
> 3. Roll dough on a lightly floured surface to 1.5cm thick. Cut 12 rings with an 8cm cutter and a 3cm hole. Rest 30 minutes until puffy.
> 4. Heat oil to 175°C. Fry 3 at a time, 60-75 seconds a side, until deep golden. Drain on kitchen paper.
> 5. Whisk glaze until smooth; if too thick, add water 1 tsp at a time. Dip the top of each warm donut; leave 10 minutes to set. Eat the same day.

887 characters. A yeast-raised ring donut — light and cooked through, never
cake — with a bright passionfruit glaze: the dough ratios (375g flour, 180ml
milk plus one egg, 50g sugar, 40g butter, 7g yeast) proof 60 minutes, rest 30
minutes after cutting, and fry at 175°C for 60–75 seconds a side. No other
entry in the field uses passionfruit.

## How it works

`main.py` (Python standard library only) writes the recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. Before writing it validates the text:
non-empty, within the bounty gate of 1–1000 characters, no control
characters, and a complete recipe — ingredients, a numbered method giving
times and temperatures, exact amounts, and a topping or glaze.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
