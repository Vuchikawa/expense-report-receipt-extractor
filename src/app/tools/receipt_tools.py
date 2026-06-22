from typing import cast

from langchain.tools import tool

from app.agents.receipt_subagent import receipt_subagent
from app.utils.images import image_data_uri, resolve_image_path
from app.utils.models import ReceiptExpense


@tool
def extract_receipt_from_image(image_path: str) -> ReceiptExpense:
    """Extract receipt data from one image.

    Args:
        image_path: Path to one receipt image.

    Returns:
        Filename, short description, and final total paid.
    """
    path = resolve_image_path(image_path)
    expense = receipt_subagent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                f"Receipt filename: {path.name}\n"
                                "Read the attached receipt and return filename, "
                                "description, and value."
                            ),
                        },
                        {
                            "type": "image_url",
                            "image_url": {"url": image_data_uri(path)},
                        },
                    ],
                }
            ]
        }
    )
    return cast(ReceiptExpense, expense["structured_response"])
