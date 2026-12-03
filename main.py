"""One Pan, One Perfect Omelette entry for make.fun.

Writes one complete omelette recipe to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Golden Sambal-Shallot Omelette (serves 1)\n"
    "Eggs: 3 large eggs, 1 tbsp milk, 1/4 tsp salt, pinch of white "
    "pepper. Fillings: 40g grated mild cheese, 2 spring onions, "
    "sliced. Extras: 15g butter, 1 tsp sambal oelek (chilli paste), "
    "1 tbsp crispy fried shallots, 1 tsp lime juice.\n"
    "1) Whisk eggs, milk, salt and pepper 30 sec till even. "
    "2) Low-medium heat: melt butter in a 20cm non-stick pan 30 sec, "
    "stir in sambal. 3) Pour in eggs; draw edges to centre 4-5 times "
    "over 60 sec for soft curds, tilting so runny egg fills gaps. "
    "4) Scatter cheese and spring onions; lid on, lowest heat, 60 sec, "
    "till cheese melts and top is glossy, barely set. 5) Fold in half "
    "onto a warm plate, rest 30 sec. Top with shallots and lime.\n"
    "Variations: add 60g cooked prawns and extra lime; or 80g "
    "mushrooms fried 3 min with 1 tsp kecap manis (sweet soy).\n"
    "Tips: 1) Room-temperature eggs whisk up fluffier. 2) Low heat "
    "plus a lid steams the top golden, never rubbery. 3) Fold while "
    "still glossy: carryover heat finishes the centre."
)


def validate(entry: str) -> str:
    """Hold the entry to the gate: UTF-8 text of 1-1000 characters."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry is {len(entry)} characters, gate allows 1-1000")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    entry.encode("utf-8")
    return entry


def main() -> int:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("written entry does not match the recipe")
    return 0


if __name__ == "__main__":
    sys.exit(main())
