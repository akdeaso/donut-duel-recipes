"""Passionfruit-Glazed Yeast Donuts (makes 12).

Writes one original complete donut recipe - ingredients with exact
amounts, a step-by-step method with times and temperatures, and a
passionfruit glaze - to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 1000 characters,
not only white space.
"""

import os
import sys

ENTRY = (
    "Passionfruit-Glazed Yeast Donuts (makes 12)\n"
    "\n"
    "Dough: 375g plain flour, 7g instant yeast, 50g caster sugar, 6g fine "
    "salt, 180ml warm milk (40°C), 1 large egg, 40g soft butter, plus 1L "
    "vegetable oil for frying.\n"
    "Glaze: 150g icing sugar, 3 tbsp passionfruit pulp (2 fruit), 1 tbsp "
    "warm water.\n"
    "\n"
    "1. Whisk flour, yeast, sugar and salt. Add milk and egg; knead 8 "
    "minutes until smooth, then knead in butter for 2 minutes.\n"
    "2. Cover and leave to rise 60 minutes in a warm place (about 25°C) "
    "until doubled in size.\n"
    "3. Roll dough on a lightly floured surface to 1.5cm thick. Cut 12 rings "
    "with an 8cm cutter and a 3cm hole. Rest 30 minutes until puffy.\n"
    "4. Heat oil to 175°C. Fry 3 at a time, 60-75 seconds a side, until "
    "deep golden. Drain on kitchen paper.\n"
    "5. Whisk glaze until smooth; if too thick, add water 1 tsp at a time. "
    "Dip the top of each warm donut; leave 10 minutes to set. Eat the same "
    "day."
)

MAX_CHARS = 1000


def validate(text):
    """Reject anything the gate would refuse, or a recipe missing a part."""
    if not text:
        raise ValueError("entry text is empty")
    if not text.strip():
        raise ValueError("entry text is only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    for ch in text:
        if ord(ch) < 0x20 and ch not in ("\n", "\t"):
            raise ValueError("entry text contains a control character: %r" % ch)
    lowered = text.lower()
    if "dough:" not in lowered and "ingredients" not in lowered:
        raise ValueError("recipe is missing its ingredients")
    if "glaze:" not in lowered and "topping" not in lowered:
        raise ValueError("recipe is missing its topping or glaze")
    if not any(line.strip().startswith("1.") for line in text.splitlines()):
        raise ValueError("recipe is missing its numbered method")
    if "°c" not in lowered and "°f" not in lowered:
        raise ValueError("method gives no temperature")
    if "minute" not in lowered and "min" not in lowered:
        raise ValueError("method gives no time")
    if not any(ch.isdigit() for ch in text):
        raise ValueError("recipe gives no exact amounts")
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
