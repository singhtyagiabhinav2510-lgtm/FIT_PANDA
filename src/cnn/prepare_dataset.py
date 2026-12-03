import hashlib
from pathlib import Path

from torchvision.datasets import Food101
from torchvision.datasets.utils import extract_archive


# Project paths
DATA_DIR = Path("data/food_classification")
ARCHIVE_PATH = DATA_DIR / "food-101.tar.gz"

# Expected checksum from installed Torchvision
EXPECTED_MD5 = Food101._MD5


def calculate_md5(file_path):

    md5 = hashlib.md5()

    with open(file_path, "rb") as file:

        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            md5.update(chunk)

    return md5.hexdigest()


def main():

    if not ARCHIVE_PATH.exists():
        raise FileNotFoundError(
            f"Dataset archive not found: {ARCHIVE_PATH}"
        )

    print("Checking dataset integrity...")

    actual_md5 = calculate_md5(ARCHIVE_PATH)

    print("Expected MD5:", EXPECTED_MD5)
    print("Actual MD5:", actual_md5)

    if actual_md5 != EXPECTED_MD5:
        raise ValueError(
            "Checksum mismatch! Download may be incomplete or corrupted."
        )

    print("\nChecksum verified successfully!")

    print("\nExtracting Food-101 dataset...")

    extract_archive(
        str(ARCHIVE_PATH),
        str(DATA_DIR)
    )

    dataset_path = DATA_DIR / "food-101"

    images_path = dataset_path / "images"
    meta_path = dataset_path / "meta"

    if not images_path.exists() or not meta_path.exists():
        raise RuntimeError(
            "Dataset extraction completed but expected folders are missing."
        )

    print("\nDataset extracted successfully!")

    print("Dataset location:", dataset_path)
    print("Images folder:", images_path)
    print("Metadata folder:", meta_path)

    print("\nFit Panda dataset preparation completed!")


if __name__ == "__main__":
    main()
