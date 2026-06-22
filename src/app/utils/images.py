import base64
import mimetypes
import re
from pathlib import Path

from app.config.settings import DATA_DIR, IMAGE_EXTENSIONS


def image_paths(data_dir: Path = DATA_DIR) -> list[Path]:
    if not data_dir.is_dir():
        raise FileNotFoundError(f"Data directory not found: {data_dir}")

    return sorted(
        path
        for path in data_dir.iterdir()
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    )


def resolve_image_path(image_path: str) -> Path:
    clean_path = re.sub(r"([\\/])\s+", r"\1", image_path.strip())
    path = Path(clean_path)

    path = path.resolve()
    if path.is_file():
        return path

    raise FileNotFoundError(f"Image not found: {path}")


def image_data_uri(path: Path) -> str:
    mime_type = mimetypes.guess_type(path.name)[0] or "image/png"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def convert_heic_folder_to_png(folder_path: Path, remove_original: bool = False) -> int:
    from PIL import Image
    from pillow_heif import register_heif_opener

    register_heif_opener()

    if not folder_path.exists():
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    heic_files = sorted(
        (
            path
            for path in folder_path.iterdir()
            if path.is_file() and path.suffix.lower() == ".heic"
        ),
        key=lambda path: path.name.lower(),
    )

    for input_path in heic_files:
        with Image.open(input_path) as image:
            output_path = input_path.with_suffix(".png")
            image.save(output_path, "PNG")

        if remove_original:
            input_path.unlink()
        print(f"Converted {input_path.name} to {output_path.name}")

    return len(heic_files)
