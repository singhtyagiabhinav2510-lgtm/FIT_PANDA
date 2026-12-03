from src.cnn.predict import predict_food
from src.nutrition.database import get_all_foods
from src.nutrition.calculator import calculate_nutrition


def run_food_nutrition():

    print("\n========== FIT PANDA ==========")
    print("Food Recognition and Nutrition Tracker")

    # Step 1: Upload/select image
    image_path = input("\nEnter food image path: ").strip().strip('"')

    # Step 2: Recognize food
    print("\nAnalyzing food image...")

    predictions = predict_food(image_path)

    print("\nFood Recognition Results:")

    for i, item in enumerate(predictions, start=1):
        print(
            f"{i}. {item['food']} "
            f"({item['confidence']}% confidence)"
        )

    # Step 3: Confirm food
    available_foods = get_all_foods()

    print("\nAvailable foods in nutrition database:")
    print(", ".join(available_foods))

    print("\nEnter the correct food name.")
    print("You can enter a prediction number (1, 2, 3)")
    print("or type a food name from the nutrition database.")

    selection = input("\nYour selection: ").strip().lower()

    if selection in ["1", "2", "3"]:
        food_name = predictions[int(selection) - 1]["food"]
    else:
        food_name = selection

    if food_name not in available_foods:
        print(
            f"\n'{food_name}' is not yet available "
            "in the nutrition database."
        )
        return

    # Step 4: Select measurement method
    print("\nChoose measurement method:")
    print("1. Count-based")
    print("2. Weight-based")

    choice = input("Your choice: ").strip()

    # Step 5: Calculate nutrition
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
        print("Invalid measurement choice.")
        return

    # Step 6: Display final results
    print("\n========== NUTRITION REPORT ==========")

    print("Food:", result["food"])
    print("Total weight:", result["total_weight_g"], "g")

    print("\nNutritional Breakdown:")
    print("Calories:", result["calories"], "kcal")
    print("Protein:", result["protein"], "g")
    print("Carbohydrates:", result["carbs"], "g")
    print("Fat:", result["fat"], "g")

    print("\n======================================")


if __name__ == "__main__":

    try:
        run_food_nutrition()

    except (ValueError, FileNotFoundError, OSError) as error:
        print("\nError:", error)
