import os
import json
import urllib.request
import urllib.error
from pathlib import Path

API_KEY = os.getenv("FDC_API_KEY")

if not API_KEY:
    raise ValueError("FDC_API_KEY not found in PowerShell.")

# Curated FNDDS records selected from our search results
SELECTED_FOODS = {
    "apple": 2709215,
    "strawberry": 2709283,
    "orange": 2709171,
    "potato": 2709382,
    "chicken_breast": 2705964,
    "pork_chop": 2705868,
    "beef_steak": 2705824,
    "hot_dog": 2706166,
    "fried_rice": 2708952,
    "lasagna": 2708750,
    "garlic_bread": 2707626,
    "nachos": 2708576,
    "onion_rings": 2710055,
    "french_toast": 2708335,
    "waffles": 2708325,
    "cheesecake": 2707861,
    "chocolate_cake": 2707866,
    "ice_cream": 2705630,
    "apple_pie": 2707995
}


def fetch_food_details(fdc_id):
    url = (
        f"https://api.nal.usda.gov/fdc/v1/food/"
        f"{fdc_id}?api_key={API_KEY}"
    )

    request = urllib.request.Request(url)

    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def main():
    results = {}

    print("Retrieving detailed USDA nutrition records...\n")

    for index, (food_name, fdc_id) in enumerate(
        SELECTED_FOODS.items(), start=1
    ):
        print(f"{index}/{len(SELECTED_FOODS)}: {food_name}")

        try:
            details = fetch_food_details(fdc_id)
            results[food_name] = details
            print("  Retrieved:", details.get("description"))

        except urllib.error.HTTPError as error:
            print("  HTTP error:", error.code)
            print(error.read().decode("utf-8"))
        except Exception as error:
            print("  Error:", error)

    output_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "usda_food_details.json"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nRetrieval completed!")
    print("Successfully retrieved:", len(results))
    print("Saved to:", output_path)


if __name__ == "__main__":
    main()
