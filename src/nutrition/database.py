import csv
from pathlib import Path


# Locate the nutrition CSV file
DATABASE_PATH = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "nutrition_database.csv"
)


def load_nutrition_database():
    """
    Load all food nutrition records from the CSV file.
    """

    if not DATABASE_PATH.exists():
        raise FileNotFoundError(
            f"Nutrition database not found: {DATABASE_PATH}"
        )

    nutrition_data = {}

    with open(DATABASE_PATH, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            food_name = row["food"].strip().lower()

            nutrition_data[food_name] = {
                "calories_per_100g": float(row["calories_per_100g"]),
                "protein_per_100g": float(row["protein_per_100g"]),
                "carbs_per_100g": float(row["carbs_per_100g"]),
                "fat_per_100g": float(row["fat_per_100g"]),
                "unit_name": row["unit_name"].strip(),
                "unit_weight_g": (
                    float(row["unit_weight_g"])
                    if row["unit_weight_g"].strip()
                    else None
                )
            }

    return nutrition_data


def get_food_info(food_name):
    """
    Retrieve nutrition information for a particular food.
    """

    database = load_nutrition_database()

    food_name = food_name.strip().lower()

    if food_name not in database:
        raise ValueError(
            f"Food '{food_name}' is not available in the database."
        )

    return database[food_name]


def get_all_foods():
    """
    Return a list of all available food names.
    """

    database = load_nutrition_database()

    return list(database.keys())


if __name__ == "__main__":

    print("Loading Fit Panda Nutrition Database...\n")

    foods = get_all_foods()

    print("Available foods:")

    for food in foods:
        print("-", food)

    print("\nTesting apple nutrition data:")

    apple = get_food_info("apple")

    print(apple)
