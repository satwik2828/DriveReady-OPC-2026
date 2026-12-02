# Day 7 – Owner Approval Workflow

## Overview
Built a human-in-the-loop multi-agent workflow using LangGraph for the Sweet Crumbs Home Bakery training case study.

The workflow ensures that an order is not saved until the owner approves it.

## Concepts Learned
- Shared workflow state using `TypedDict`
- LangGraph `StateGraph`
- Agent hand-offs through shared state
- Human-in-the-Loop (HITL)
- Workflow interruption using `interrupt()`
- Resuming workflows using `Command(resume=...)`
- Checkpointing using `InMemorySaver`
- Conditional routing
- Separating operations into tools

## Project Structure

```text
Day-7/
├── app.py
├── graph.py
├── tools.py
└── README.md
```

## Workflow

1. Sales & Support receives the customer's request.
2. An order draft is prepared.
3. The workflow pauses using `interrupt()`.
4. The owner reviews the order.
5. `Command(resume=...)` resumes the workflow.
6. If approved, Operations calls `save_order()`.
7. If rejected, the rejection handler responds without saving.

## Technologies Used
- Python 3.11
- LangGraph 1.2.24
- TypedDict
- InMemorySaver

## Testing

### Approval Test
- Owner input: `yes`
- Result: Order saved successfully (simulated).

### Rejection Test
- Owner input: `no`
- Result: Order rejected; nothing saved.

Both tests passed.

## Important Note
The `save_order()` function currently simulates saving an order. No real database integration is implemented.

This is a standalone training example based on the Sweet Crumbs Home Bakery case study. It is separate from the DriveReady seafood chatbot.

## Learning Outcome
Learned how to build a multi-agent workflow with human approval, checkpointing, interruption, resumption, and conditional routing using LangGraph.