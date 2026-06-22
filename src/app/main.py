from __future__ import annotations

import sys
from pathlib import Path
from typing import cast

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.agents.supervisor import supervisor_agent
from app.config.settings import DATA_DIR, OUTPUT_CSV, ROOT_DIR
from app.utils.images import image_paths
from app.utils.models import ReceiptExpenses


def run(data_dir: Path = DATA_DIR) -> ReceiptExpenses:
    paths = image_paths(data_dir)
    if not paths:
        return ReceiptExpenses(receipt_expenses=[])

    path_list = "\n".join(f"{path.relative_to(ROOT_DIR).as_posix()}" for path in paths)
    result = supervisor_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "Extract each receipt image below and return the final structured response.\n\n"
                        f"{path_list}"
                    ),
                }
            ]
        }
    )
    return cast(ReceiptExpenses, result["structured_response"])


def main():
    rows = run().model_dump()["receipt_expenses"]
    pd.DataFrame(rows).to_csv(OUTPUT_CSV)
    print(f"CSV saved to {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
