# Day 3 – Your First Agent: LangChain Basics

## Objective
Learn the fundamentals of AI agents and build a LangChain-powered chatbot using Groq.

## Concepts Learned
- Difference between a chatbot and an AI agent.
- Agent components: Brain, Instructions, Tools and Memory.
- Agent loop: Think → Act → Observe → Repeat.
- Introduction to LangChain.
- Prompt templates and message history.
- Automated chatbot testing using CSV files.

## Implementation
Built a seafood business assistant using:
- Python
- LangChain
- ChatGroq
- Groq API
- Conversation history
- CSV-based automated testing

## Features
- Answers seafood price queries.
- Compares product prices.
- Maintains recent conversation history.
- Handles unknown product queries according to system instructions.
- Includes automated tests.

## Test Results

**6/6 tests passed.**

| Test | Result |
|---|---|
| Prawns price | PASS |
| Crab price | PASS |
| Rohu Fish price | PASS |
| Pomfret price | PASS |
| Cheaper product comparison | PASS |
| Unknown product query | PASS |

## Run the Project

Interactive chatbot:

```bash
python Day-3/task.py
```

Run automated tests:

```bash
python Day-3/task.py --test
```

## Important Note
This implementation is a LangChain chatbot with conversation history. Tool-based autonomous agent functionality will be explored in subsequent lessons.

## Outcome
Successfully built and tested a LangChain-powered chatbot with conversation memory and automated CSV testing.
