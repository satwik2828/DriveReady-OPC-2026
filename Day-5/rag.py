
import json
from pathlib import Path

import chromadb
from langchain.tools import tool

# Load FAQ data
FAQ_FILE = Path(__file__).with_name("faqs.json")

with open(FAQ_FILE, "r", encoding="utf-8") as file:
    faqs = json.load(file)

# Create a persistent ChromaDB database
client = chromadb.PersistentClient(
    path=str(Path(__file__).with_name("chroma_db"))
)

# Create or access the FAQ collection
collection = client.get_or_create_collection(
    name="seafood_faqs"
)

# Store FAQ questions and answers
for index, faq in enumerate(faqs):
    collection.upsert(
        ids=[f"faq_{index}"],
        documents=[
            f"Question: {faq['question']} Answer: {faq['answer']}"
        ]
    )

print("FAQ knowledge base loaded successfully!")


@tool
def search_faq(question: str) -> list:
    """Search the seafood FAQ knowledge base for relevant business information and policies."""

    results = collection.query(
        query_texts=[question],
        n_results=3
    )

    documents = results["documents"][0]

    if not documents:
        return ["No relevant FAQ information found. Please confirm with the vendor."]

    return documents


# Test FAQ retrieval independently
if __name__ == "__main__":
    question = input("Ask a business-related question: ")

    results = search_faq.invoke({"question": question})

    print("\nRetrieved FAQ information:")

    for result in results:
        print("-", result)
