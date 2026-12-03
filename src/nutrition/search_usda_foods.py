import os
import json
import urllib.parse
import urllib.request
from pathlib import Path

API_KEY = os.getenv("FDC_API_KEY")

if not API_KEY:
    raise ValueError(
        "API key not found. Set FDC_API_KEY in PowerShell."
    )

FOODS_TO_SEARCH = [
    "apple", "banana", "broccoli", "carrot", "strawberry",
    "orange", "potato", "egg", "chicken breast", "salmon",
    "pork chop", "beef steak", "shrimp", "pizza", "hamburger",
    "hot dog", "fried rice", "lasagna", "ramen", "spaghetti",
    "sushi", "french fries", "garlic bread", "nachos",
    "sandwich", "onion rings", "pancakes", "french toast",
    "omelette", "waffles", "cheesecake", "chocolate cake",
    "ice cream", "donut", "apple pie"
]

def search_food(food_name):
    url = "https://api.nal.usda.gov/fdc/v1/foods/search"

    params = {
        "api_key": API_KEY,
        "query": food_name,
        "dataType": ["Survey (FNDDS)"],
        "pageSize": 5
    }

    query_string = urllib.parse.urlencode(params, doseq=True)
    request_url = f"{url}?{query_string}"

    request = urllib.request.Request(request_url)

    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))

    candidates = []

    for item in data.get("foods", []):
        candidates.append({
            "fdc_id": item.get("fdcId"),
            "description": item.get("description"),
            "data_type": item.get("dataType")
        })

    return candidates


def main():
    all_results = {}

    print("Searching USDA FNDDS database...\n")

    for index, food in enumerate(FOODS_TO_SEARCH, start=1):
        print(f"{index}/{len(FOODS_TO_SEARCH)} Searching: {food}")

        try:
            all_results[food] = search_food(food)
        except Exception as error:
            print(f"Could not search {food}: {error}")
            all_results[food] = []

    output_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "usda_food_candidates.json"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(all_results, file, indent=4)

    print("\nSearch completed!")
    print("Results saved to:", output_path)


if __name__ == "__main__":
    main()
