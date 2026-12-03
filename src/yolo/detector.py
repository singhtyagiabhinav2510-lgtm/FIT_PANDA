from ultralytics import YOLO
import torch
import os


# Load pretrained YOLO model
MODEL_PATH = "yolo11n.pt"

DEVICE = 0 if torch.cuda.is_available() else "cpu"

# Food categories supported by the pretrained COCO model
FOOD_CLASSES = {
    "apple",
    "banana",
    "sandwich",
    "orange",
    "broccoli",
    "carrot",
    "hot dog",
    "pizza",
    "donut",
    "cake"
}


def load_model():
    model = YOLO(MODEL_PATH)
    return model


def detect_food(image_path, confidence=0.25):

    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    model = load_model()

    results = model.predict(
        source=image_path,
        conf=confidence,
        device=DEVICE,
        verbose=False
    )

    detections = []

    for result in results:
        for box in result.boxes:

            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            confidence_score = float(box.conf[0])

            # Keep only food categories
            if class_name in FOOD_CLASSES:

                coordinates = box.xyxy[0].tolist()

                detections.append({
                    "food": class_name,
                    "confidence": round(confidence_score * 100, 2),
                    "box": [round(value, 2) for value in coordinates]
                })

        # Save image with detection boxes
        result.save(filename="yolo_detection.jpg")

    return detections


if __name__ == "__main__":

    image_path = input("Enter food image path: ")

    try:
        detections = detect_food(image_path)

        print("\nYOLO Food Detection Results:")

        if not detections:
            print("No supported food items detected.")

        for item in detections:
            print(
                f"Food: {item['food']} | "
                f"Confidence: {item['confidence']}%"
            )

        print("\nAnnotated image saved as yolo_detection.jpg")

    except Exception as error:
        print("Detection failed:", error)
