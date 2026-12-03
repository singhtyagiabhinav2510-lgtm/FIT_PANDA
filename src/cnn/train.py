import json
import torch
import torch.nn as nn
import torch.optim as optim

from pathlib import Path
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, transforms

from src.cnn.model import create_model


# =====================================
# 1. CONFIGURATION
# =====================================

DATA_DIR = Path("data/food_classification")
MODEL_DIR = Path("models/cnn")

MODEL_DIR.mkdir(parents=True, exist_ok=True)

BATCH_SIZE = 16
EPOCHS = 1
LEARNING_RATE = 0.001
VALIDATION_RATIO = 0.10

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print("Using device:", DEVICE)

if DEVICE.type == "cuda":
    print("GPU:", torch.cuda.get_device_name(0))


# =====================================
# 2. IMAGE TRANSFORMATIONS
# =====================================

train_transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.RandomHorizontalFlip(),
    transforms.RandomRotation(10),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

val_transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# =====================================
# 3. LOAD FOOD-101 DATASET
# =====================================

dataset_path = DATA_DIR / "food-101"

train_dataset = datasets.Food101(
    root=DATA_DIR,
    split="train",
    transform=train_transform,
    download=False
)

val_dataset = datasets.Food101(
    root=DATA_DIR,
    split="train",
    transform=val_transform,
    download=False
)

class_names = train_dataset.classes

num_classes = len(class_names)

print("Number of classes:", num_classes)
print("Total training images:", len(train_dataset))


# =====================================
# 4. TRAIN / VALIDATION SPLIT
# =====================================

generator = torch.Generator().manual_seed(42)

indices = torch.randperm(
    len(train_dataset),
    generator=generator
).tolist()

val_size = int(
    len(indices) * VALIDATION_RATIO
)

val_indices = indices[:val_size]
train_indices = indices[val_size:]

train_subset = Subset(
    train_dataset,
    train_indices
)

val_subset = Subset(
    val_dataset,
    val_indices
)

train_loader = DataLoader(
    train_subset,
    batch_size=BATCH_SIZE,
    shuffle=True,
    num_workers=0,
    pin_memory=(DEVICE.type == "cuda")
)

val_loader = DataLoader(
    val_subset,
    batch_size=BATCH_SIZE,
    shuffle=False,
    num_workers=0,
    pin_memory=(DEVICE.type == "cuda")
)

print("Training samples:", len(train_subset))
print("Validation samples:", len(val_subset))


# =====================================
# 5. CREATE RESNET50 MODEL
# =====================================

model = create_model(
    num_classes=num_classes,
    pretrained=True
)

model = model.to(DEVICE)

criterion = nn.CrossEntropyLoss()

optimizer = optim.Adam(
    model.fc.parameters(),
    lr=LEARNING_RATE
)


# =====================================
# 6. TRAINING FUNCTION
# =====================================

def train_one_epoch():

    model.train()

    running_loss = 0.0
    correct = 0
    total = 0

    for images, labels in train_loader:

        images = images.to(DEVICE)
        labels = labels.to(DEVICE)

        optimizer.zero_grad()

        outputs = model(images)

        loss = criterion(outputs, labels)

        loss.backward()

        optimizer.step()

        running_loss += loss.item()

        predictions = outputs.argmax(dim=1)

        total += labels.size(0)

        correct += (
            predictions == labels
        ).sum().item()

    epoch_loss = running_loss / len(train_loader)

    accuracy = 100 * correct / total

    return epoch_loss, accuracy


# =====================================
# 7. VALIDATION FUNCTION
# =====================================

def validate():

    model.eval()

    running_loss = 0.0
    correct = 0
    total = 0

    with torch.no_grad():

        for images, labels in val_loader:

            images = images.to(DEVICE)
            labels = labels.to(DEVICE)

            outputs = model(images)

            loss = criterion(outputs, labels)

            running_loss += loss.item()

            predictions = outputs.argmax(dim=1)

            total += labels.size(0)

            correct += (
                predictions == labels
            ).sum().item()

    val_loss = running_loss / len(val_loader)

    accuracy = 100 * correct / total

    return val_loss, accuracy


# =====================================
# 8. TRAINING LOOP
# =====================================

best_accuracy = 0.0

for epoch in range(EPOCHS):

    print(f"\nEpoch {epoch + 1}/{EPOCHS}")

    train_loss, train_accuracy = train_one_epoch()

    val_loss, val_accuracy = validate()

    print(
        f"Train Loss: {train_loss:.4f} | "
        f"Train Accuracy: {train_accuracy:.2f}%"
    )

    print(
        f"Validation Loss: {val_loss:.4f} | "
        f"Validation Accuracy: {val_accuracy:.2f}%"
    )

    if val_accuracy > best_accuracy:

        best_accuracy = val_accuracy

        torch.save(
            model.state_dict(),
            MODEL_DIR / "food_resnet50.pth"
        )

        with open(
            MODEL_DIR / "class_names.json",
            "w"
        ) as file:

            json.dump(class_names, file)

        print("Best model saved!")


# =====================================
# 9. TRAINING COMPLETE
# =====================================

print("\nTraining completed!")

print(
    "Best validation accuracy:",
    round(best_accuracy, 2),
    "%"
)

print("Model location:", MODEL_DIR)
