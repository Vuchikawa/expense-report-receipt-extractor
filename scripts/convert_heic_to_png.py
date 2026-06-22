import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from app.config.settings import DATA_DIR
from app.utils.images import convert_heic_folder_to_png


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert HEIC images to PNG.")
    parser.add_argument(
        "--input",
        type=Path,
        default=DATA_DIR,
        help="Folder with HEIC images.",
    )
    parser.add_argument(
        "--remove-original",
        action="store_true",
        help="Remove HEIC files after successful conversion.",
    )
    args = parser.parse_args()

    converted = convert_heic_folder_to_png(
        args.input,
        remove_original=args.remove_original,
    )
    print(f"Converted files: {converted}")


if __name__ == "__main__":
    main()
