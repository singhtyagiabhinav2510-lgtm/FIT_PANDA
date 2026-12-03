from src.nutrition.database import get_food_info


def calculate_nutrition(food_name, quantity=None, weight_g=None):
    """
    Calculate calories, protein, carbohydrates and fats.

    Use either:
    - quantity: number of standard food units
    - weight_g: food weight in grams
    """

    food = get_food_info(food_name)

    # Make sure the user selects only one measurement method
    if (quantity is None and weight_g is None) or (
        quantity is not None and weight_g is not None
    ):
        raise ValueError(
            "Provide either quantity or weight_g, not both."
        )

    # Count-based calculation
    if quantity is not None:

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        unit_weight = food["unit_weight_g"]

        if unit_weight is None:
            raise ValueError(
                f"No standard unit weight available for {food_name}. "
                "Please use weight-based measurement."
            )

        total_weight = quantity * unit_weight

    # Weight-based calculation
    else:

        if weight_g <= 0:
            raise ValueError("Weight must be greater than zero.")

        total_weight = weight_g

    # Calculate nutritional values
    multiplier = total_weight / 100

    calories = food["calories_per_100g"] * multiplier
    protein = food["protein_per_100g"] * multiplier
    carbs = food["carbs_per_100g"] * multiplier
    fat = food["fat_per_100g"] * multiplier

    return {
        "food": food_name,
        "total_weight_g": round(total_weight, 2),
        "calories": round(calories, 2),
        "protein": round(protein, 2),
        "carbs": round(carbs, 2),
        "fat": round(fat, 2)
    }


if __name__ == "__main__":

    print("FIT PANDA - NUTRITION CALCULATOR")

    food_name = input("\nEnter food name: ").strip().lower()

    print("\nChoose measurement method:")
    print("1. Count-based")
    print("2. Weight-based")

    choice = input("Enter choice (1 or 2): ").strip()

    try:

        if choice == "1":
            quantity = float(input("Enter quantity: "))

            result = calculate_nutrition(
                food_name,
                quantity=quantity
            )

        elif choice == "2":
            weight = float(input("Enter weight in grams: "))

            result = calculate_nutrition(
                food_name,
                weight_g=weight
            )

        else:
            raise ValueError("Invalid measurement choice.")

        print("\n----- NUTRITION RESULTS -----")
        print("Food:", result["food"])
        print("Total weight:", result["total_weight_g"], "g")
        print("Calories:", result["calories"], "kcal")
        print("Protein:", result["protein"], "g")
        print("Carbohydrates:", result["carbs"], "g")
        print("Fat:", result["fat"], "g")

    except (ValueError, KeyError) as error:
        print("\nError:", error)
