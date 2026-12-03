import csv
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_PATH = PROJECT_ROOT / "data" / "usda_food_details.json"
OUTPUT_PATH = PROJECT_ROOT / "data" / "nutrition_database_usda_preview.csv"

# Use only serving descriptions and gram weights present in USDA records.
SELECTED_PORTIONS = {
    "apple": ("medium apple", "1 medium"),
    "strawberry": ("strawberry", "1 fruit"),
    "orange": ("medium orange", "1 fruit"),
    "potato": ("potato", "1 potato, any size"),
    "chicken_breast": ("chicken breast", "1 breast"),
    "pork_chop": ("regular pork chop", "1 regular"),
    "beef_steak": ("regular steak", "1 regular"),
    "hot_dog": ("regular hot dog", "1 regular"),
    "fried_rice": ("cup cooked", "1 cup"),
    "lasagna": ("cup cooked", "1 cup"),
    "garlic_bread": ("medium slice", "1 medium slice"),
    "nachos": ("order", "1 order"),
    "onion_rings": ("onion ring", "1 ring"),
    "french_toast": ("slice", "1 slice, any size"),
    "waffles": ("medium waffle", "1 medium waffle"),
    "cheesecake": ("slice", "1 piece/slice, any size"),
    "chocolate_cake": (
        "cake slice",
        "1 regular or small piece/slice, 2+ layer cake"
    ),
    "ice_cream": ("scoop", "1 scoop"),
    "apple_pie": ("regular slice", "1 regular slice"),
}

NUTRIENT_IDS = {
    1008: "calories_per_100g",
    1003: "protein_per_100g",
    1005: "carbs_per_100g",
    1004: "fat_per_100g",
}


def extract_nutrients(food_details):
    nutrients = {}

    for item in food_details.get("foodNutrients", []):
        nutrient = item.get("nutrient", {})
        nutrient_id = nutrient.get("id")

        if nutrient_id in NUTRIENT_IDS:
            nutrients[NUTRIENT_IDS[nutrient_id]] = item.get("amount")

    return nutrients


def extract_portion(food_details, food_key):
    unit_name, target_description = SELECTED_PORTIONS[food_key]

    for portion in food_details.get("foodPortions", []):
        if portion.get("portionDescription") == target_description:
            gram_weight = portion.get("gramWeight")

            if gram_weight and gram_weight > 0:
                return unit_name, gram_weight

    # Do not invent a serving weight if USDA has no matching portion.
    return "", ""


def main():
    if not INPUT_PATH.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_PATH}")

    with open(INPUT_PATH, "r", encoding="utf-8") as file:
        all_foods = json.load(file)

    rows = []

    print("Building USDA nutrition CSV preview...\n")

    for food_key, details in all_foods.items():
        nutrients = extract_nutrients(details)

        missing = [
            field for field in NUTRIENT_IDS.values()
            if nutrients.get(field) is None
        ]

        if missing:
            print(f"Skipping {food_key}: missing {missing}")
            continue

        unit_name, unit_weight = extract_portion(details, food_key)

        row = {
            "food": food_key,
            **nutrients,
            "unit_name": unit_name,
            "unit_weight_g": unit_weight,
            "usda_food_name": details.get("description", ""),
            "fdc_id": details.get("fdcId", ""),
            "source": "USDA FoodData Central - Survey (FNDDS)",
        }

        rows.append(row)

        if unit_weight:
            print(f"{food_key}: {nutrients['calories_per_100g']} kcal/100g")
            print(f"  Serving: {unit_name} = {unit_weight} g")
        else:
            print(f"{food_key}: nutrition retrieved; weight-based entry only")

    fieldnames = [
        "food",
        "calories_per_100g",
        "protein_per_100g",
        "carbs_per_100g",
        "fat_per_100g",
        "unit_name",
        "unit_weight_g",
        "usda_food_name",
        "fdc_id",
        "source",
    ]

    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print("\nCSV preview created successfully!")
    print("Food records:", len(rows))
    print("Output:", OUTPUT_PATH)


if __name__ == "__main__":
    main()
