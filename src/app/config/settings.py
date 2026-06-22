import os
from pathlib import Path

from langchain_ollama import ChatOllama

ROOT_DIR = Path(__file__).resolve().parents[3]
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "output"
OUTPUT_CSV = OUTPUT_DIR / "expenses.csv"
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def build_model() -> ChatOllama:
    return ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "gemma4:12b"),
        base_url=os.getenv("OLLAMA_BASE_URL"),
        temperature=0,
    )
