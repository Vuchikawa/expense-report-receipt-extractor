import re
from typing import Any

from pydantic import BaseModel, Field, field_validator


class ReceiptExpense(BaseModel):
    """One expense extracted from one receipt."""

    filename: str = Field(
        description="Image file name.",
    )
    description: str = Field(
        description="Short receipt description, up to 60 characters.",
        max_length=60,
    )
    value: float = Field(
        description="Final total paid on the receipt.",
    )

    @field_validator("description", mode="before")
    @classmethod
    def clean_description(cls, value: Any) -> str:
        return str(value).strip()[:60]

    @field_validator("value", mode="before")
    @classmethod
    def parse_money(cls, value: Any) -> float:
        if isinstance(value, int | float):
            return float(value)

        text = re.sub(r"[^\d,.-]", "", str(value))
        if "," in text and "." in text:
            text = text.replace(".", "").replace(",", ".")
        else:
            text = text.replace(",", ".")

        return float(text)


class ReceiptExpenses(BaseModel):
    """Compilation of all processed receipts."""

    receipt_expenses: list[ReceiptExpense] = Field(
        description="Receipts extracted from the images, in the same order.",
    )
