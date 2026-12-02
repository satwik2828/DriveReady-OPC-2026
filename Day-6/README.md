# Day 6 – Multi-Agent Workflows with LangGraph

## Overview
Built a multi-agent workflow for the Sathemmatalli Sea Foods AI Assistant using LangGraph.

The workflow separates customer queries into different tasks and routes them to the appropriate agent.

## Concepts Learned
- Multi-agent architecture
- LangGraph StateGraph
- Workflow state management
- Intent classification
- Conditional routing
- FAQ Agent and Order Agent
- Agent hand-offs
- Workflow visualization

## Project Structure

```text
Day-6/
├── workflow.py
├── seafood_workflow.png
└── README.md
```

## Agents

### 1. FAQ Agent
- Handles business-related questions.
- Uses the Day-5 RAG knowledge base.
- Retrieves relevant information from the FAQ documents.
- Avoids inventing business information.

### 2. Order Agent
- Handles customer order-related requests.
- Uses the previously developed seafood order functionality.
- Supports structured order processing.

## Workflow Routing

The workflow identifies the customer's intent:

- `faq` – Routes to the FAQ Agent.
- `order` – Routes to the Order Agent.
- `other` – Handles requests outside the supported categories.

## Technologies Used
- Python 3.11
- LangGraph
- LangChain
- LangChain-Groq
- ChromaDB
- Pydantic

## Workflow Diagram

The `seafood_workflow.png` file illustrates the multi-agent workflow and its routing structure.

## Learning Outcome
Learned how to organize an AI application into specialized agents, manage shared workflow state, and route tasks using LangGraph.

## Important Note
This project uses the business information provided for Sathemmatalli Sea Foods. Order confirmation and business policies must not be invented or assumed.