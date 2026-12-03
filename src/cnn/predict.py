import json
import torch
from PIL import Image
from torchvision import transforms

from src.cnn.model import create_model


# File paths
MODEL_PATH = "models/cnn/food_resnet50.pth"
CLASS_NAMES_PATH = "models/cnn/class_names.json"

# Use GPU if available
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


# Same preprocessing used during validation
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


def load_model():
    # Load food category names
    with open(CLASS_NAMES_PATH, "r") as file:
        class_names = json.load(file)

    # Create model architecture
    model = create_model(
        num_classes=len(class_names),
        pretrained=False
    )

    # Load trained weights
    state_dict = torch.load(
        MODEL_PATH,
        map_location=DEVICE,
        weights_only=True
    )

    model.load_state_dict(state_dict)
    model.to(DEVICE)
    model.eval()

    return model, class_names


def predict_food(image_path):
    # Load model
    model, class_names = load_model()

    # Open and prepare image
    image = Image.open(image_path).convert("RGB")
    image_tensor = transform(image).unsqueeze(0).to(DEVICE)

    # Make prediction
    with torch.no_grad():
        outputs = model(image_tensor)
        probabilities = torch.softmax(outputs, dim=1)

    # Get top 3 predictions
    top_probabilities, top_indices = torch.topk(
        probabilities,
        k=3,
        dim=1
    )

    results = []

    for probability, index in zip(
        top_probabilities[0],
        top_indices[0]
    ):
        results.append({
            "food": class_names[index.item()],
            "confidence": round(probability.item() * 100, 2)
        })

    return results


if __name__ == "__main__":
    image_path = input("Enter food image path: ")

    try:
        predictions = predict_food(image_path)

        print("\nFood Recognition Results:")

        for i, result in enumerate(predictions, start=1):
            print(
                f"{i}. {result['food']} "
                f"- {result['confidence']}%"
            )

    except Exception as error:
        print("Prediction failed:", error)
