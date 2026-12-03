from torchvision.datasets import Food101

from pathlib import Path


# Dataset storage location
DATA_DIR = Path("data/food_classification")

DATA_DIR.mkdir(parents=True, exist_ok=True)


print("Starting Food-101 download...")
print("This may take some time.")


# Download training images
train_dataset = Food101(
    root=DATA_DIR,
    split="train",
    download=True
)

print("Training dataset downloaded!")


# Download test images
test_dataset = Food101(
    root=DATA_DIR,
    split="test",
    download=True
)

print("Test dataset downloaded!")


# Dataset information
print("\n--------- DATASET DETAILS ---------")

print("Training images:", len(train_dataset))
print("Testing images:", len(test_dataset))

print("Number of food categories:", len(train_dataset.classes))

print("\nFood categories:")
print(train_dataset.classes)

print("\nDataset preparation completed!")
