from langchain.agents import create_agent

from app.config.settings import build_model
from app.prompts.receipt_prompts import RECEIPT_SUBAGENT_PROMPT
from app.utils.models import ReceiptExpense

receipt_subagent = create_agent(
    model=build_model(),
    system_prompt=RECEIPT_SUBAGENT_PROMPT,
    response_format=ReceiptExpense,
)
