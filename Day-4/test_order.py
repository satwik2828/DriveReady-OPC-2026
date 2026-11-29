import sys
from pathlib import Path
from runpy import run_path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from langchain_groq import ChatGroq
from shared.config import GROQ_API_KEY, GROQ_MODEL

SeafoodOrder = run_path(
    str(Path(__file__).with_name("order_model.py"))
)["SeafoodOrder"]

llm = ChatGroq(
    model=GROQ_MODEL,
    temperature=0,
    api_key=GROQ_API_KEY
)

structured_llm = llm.with_structured_output(SeafoodOrder)

result = structured_llm.invoke(
    "Create an order for customer Ravi, who wants 2 kg of Crab."
)

print("Structured Order:")
print(result)
print("\nTotal: ₹700")