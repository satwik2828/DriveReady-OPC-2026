# Day 5 – Memory and RAG

## Overview
Implemented conversation memory, customer memory, and Retrieval-Augmented Generation (RAG) for the Sathemmatalli Sea Foods AI Assistant.

## Features

### 1. Conversation Memory
- Uses LangGraph `InMemorySaver`.
- Maintains conversation history using a unique `thread_id`.
- Remembers information during the same conversation.

### 2. Customer Memory
- Stores customer information in a local JSON file.
- Supports saving and retrieving customer preferences.
- Implemented using `customer_memory.py`.

### 3. RAG with ChromaDB
- Stores business FAQs in a ChromaDB vector database.
- Uses semantic similarity to retrieve relevant information.
- Implemented the `search_faq` tool in `rag.py`.
- Retrieves business policies and general FAQ information.

### 4. AI Agent Tools
- `get_price` – Retrieves seafood prices.
- `check_stock` – Checks available stock.
- `calculate_total` – Calculates total cost.
- `search_faq` – Retrieves relevant FAQ information.

## Project Files

- `task.py` – AI agent with conversation memory and tools.
- `customer_memory.py` – Customer information storage.
- `customers.json` – Local customer data (ignored by Git).
- `faqs.json` – Business FAQ knowledge base.
- `rag.py` – ChromaDB-based FAQ retrieval.
- `chroma_db/` – Persistent vector database (ignored by Git).

## How to Run

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Run the RAG system:

```powershell
python Day-5\rag.py
```

Run the AI agent:

```powershell
python Day-5\task.py
```

## Technologies Used

- Python
- LangChain
- LangGraph
- Groq API
- ChromaDB
- JSON

## Current Limitations

- Customer memory is implemented separately and is not yet integrated into the agent.
- Conversation memory uses an in-memory checkpointer and does not persist after the process ends.
- Google Sheets integration and actual order placement are not implemented.
- Business inventory and FAQ information use demonstration data and may require vendor confirmation.
