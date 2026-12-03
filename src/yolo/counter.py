from collections import Counter
from src.yolo.detector import detect_food


def count_food(image_path, confidence=0.40):

    # Detect food items using YOLO
    detections = detect_food(
        image_path,
        confidence=confidence
    )

    # Count detected objects by food category
    food_counts = Counter(
        item["food"] for item in detections
    )

    total_items = sum(food_counts.values())

    return {
        "total_items": total_items,
        "food_counts": dict(food_counts),
        "detections": detections
    }


if __name__ == "__main__":

    image_path = input("Enter food image path: ")

    try:
        results = count_food(image_path)

        print("\nFood Counting Results:")

        print("Total detected items:", results["total_items"])

        print("\nCategory-wise count:")

        if not results["food_counts"]:
            print("No food items detected.")

        for food, count in results["food_counts"].items():
            print(f"{food}: {count}")

    except Exception as error:
        print("Counting failed:", error)
