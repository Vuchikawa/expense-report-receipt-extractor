from langchain.agents import create_agent

from app.config.settings import build_model
from app.prompts.receipt_prompts import SUPERVISOR_PROMPT
from app.tools.receipt_tools import extract_receipt_from_image
from app.utils.models import ReceiptExpenses

supervisor_agent = create_agent(
    model=build_model(),
    tools=[extract_receipt_from_image],
    system_prompt=SUPERVISOR_PROMPT,
    response_format=ReceiptExpenses,
)
