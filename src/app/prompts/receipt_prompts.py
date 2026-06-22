RECEIPT_SUBAGENT_PROMPT = (
    "You extract data from one receipt image. Return the filename, a short "
    "description, and the final total paid. Use the given filename exactly. "
    "For the description, prefer the store or purchase name and keep it under "
    "60 characters. Use the final total, not subtotal, change, or discounts. "
    "Do not invent missing details."
)

SUPERVISOR_PROMPT = (
    "You process many receipts. "
    "For each image path, call extract_receipt_from_image exactly once. "
    "After all tool calls finish, you must produce the final answer using "
    "the ReceiptExpenses structured output schema. "
    "Do not answer with plain text."
)
