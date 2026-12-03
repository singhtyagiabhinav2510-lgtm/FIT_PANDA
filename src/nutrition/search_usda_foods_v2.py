import os
import json
import urllib.parse
import urllib.request
from pathlib import Path

API_KEY = os.getenv("FDC_API_KEY")

if not API_KEY:
    raise ValueError("FDC_API_KEY not found in PowerShell.")

# More specific USDA search terms
FOODS_TO_SEARCH = {
    "apple": "Apples, raw",
    "banana": "Bananas, raw",
    "broccoli": "Broccoli, cooked",
    "carrot": "Carrots, raw",
    "orange": "Oranges, raw",
    "egg": "Egg, whole, cooked",
    "salmon": "Salmon, cooked",
    "shrimp": "Shrimp, cooked",
    "hamburger": "Hamburger, regular",
    "hot_dog": "Hot dog",
    "ramen": "Ramen noodles, cooked",
    "sushi": "Sushi",
    "french_fries": "French fries",
    "nachos": "Nachos",
    "onion_rings": "Onion rings",
    "pancakes": "Pancakes, plain",
    "omelette": "Omelet, plain",
    "chocolate_cake": "Chocolate cake",
    "ice_cream": "Ice cream, vanilla",
    "donut": "Doughnut, glazed",
    "apple_pie": "Apple pie",
    "spaghetti": "Spaghetti with sauce",
    "pizza": "Pizza, cheese",
    "sandwich": "Sandwich, turkey"
}


def search_food(search_term):
    url = "https://api.nal.usda.gov/fdc/v1/foods/search"

    params = {
        "api_key": API_KEY,
        "query": search_term,
        "dataType": ["Survey (FNDDS)"],
        "pageSize": 10
    }

    request_url = url + "?" + urllib.parse.urlencode(
        params, doseq=True
    )

    request = urllib.request.Request(request_url)

    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))

    return [
        {
            "fdc_id": item.get("fdcId"),
            "description": item.get("description"),
            "data_type": item.get("dataType")
        }
        for item in data.get("foods", [])
    ]


def main():
    results = {}

    print("Searching USDA FNDDS for improved matches...\n")

    for index, (food, term) in enumerate(
        FOODS_TO_SEARCH.items(), start=1
    ):
        print(f"{index}/{len(FOODS_TO_SEARCH)}: {food}")

        try:
            results[food] = {
                "search_term": term,
                "candidates": search_food(term)
            }
        except Exception as error:
            print("Search error:", error)
            results[food] = {
                "search_term": term,
                "candidates": [],
                "error": str(error)
            }

    output_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "usda_food_candidates_v2.json"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nSearch completed!")
    print("Results saved to:", output_path)


if __name__ == "__main__":
    main()
