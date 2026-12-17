import os

CARD = """MIDNIGHT CHILI-CRISP PEANUT NOODLES
Silky, salty-sweet, tangy heat. Serves 1, 10 min,
one pot plus your eating bowl. No shop trip.

NEED
100g dry noodles/spaghetti; 80g frozen peas
Sauce: 2 tbsp peanut butter, 1 tbsp soy sauce,
2 tsp chili crisp + its oil, 1 tsp honey/sugar,
1 tsp vinegar/lemon, 1 grated garlic clove
(or 1/4 tsp garlic powder)
Optional: 1 tbsp crushed peanuts

METHOD
1. Boil 1.5L water + 1 tsp salt. Cook noodles
1 min under packet time; peas in for last 2 min.
2. Meanwhile whisk sauce in your eating bowl.
Thick and pasty is right; do not thin it yet.
3. Save 120ml cooking water, drain, tip noodles
and peas straight onto the sauce.
4. Toss in hot water 1 tbsp at a time. At 3-4
tbsp it turns glossy and clings: stop, top, eat.

PRO TIP
Flooded or chilled, peanut sauce seizes;
spoon-by-spoon hot water keeps it silky, not soupy.
No chili crisp? 1 tsp sriracha + 1 tsp oil.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
