
# Day 8 – An AI Workforce with a Supervisor

## Project Overview

This project demonstrates a multi-agent AI workforce for Sweet Crumbs Home Bakery using LangGraph.

A supervisor coordinates different agents and manages the workflow between customer enquiries, marketing drafts, owner approval, order processing, and invoice generation.

## Agents

1. **Marketing Agent**
   - Creates promotional content.
   - Prepares drafts for owner review.
   - Does not publish posts.

2. **Sales & Support Agent**
   - Handles customer enquiries.
   - Answers FAQs using available tools.
   - Provides menu and working-hour information.
   - Does not save orders.

3. **Owner Approval Agent**
   - Requests owner approval before order processing.
   - Handles approval and rejection decisions.

4. **Operations Agent**
   - Saves approved orders.
   - Generates invoices.
   - Does not process rejected orders.

5. **Supervisor**
   - Coordinates the agents.
   - Controls workflow routing.
   - Ensures operations run after approval.

## Project Structure

```text
Day-8/
├── app.py
├── team.py
├── agents.py
├── tools.py
├── README.md
├── team.log
├── data/
│   └── orders.csv
└── tests/
    └── tests.csv
```

## Technologies Used

- Python 3.11
- LangGraph
- LangChain
- LangChain-Groq
- Groq LLM
- Pydantic
- CSV file storage

## Tools Implemented

- `get_price()` – Retrieves menu prices.
- `is_open()` – Returns bakery working hours.
- `search_faq()` – Answers common questions.
- `save_order()` – Saves orders after owner approval.

## Workflow

Customer Message → Supervisor → Sales / Marketing → Owner Approval → Operations → Invoice

Marketing drafts are prepared separately for owner review.

## Testing

The following behaviours were tested:

- FAQ handling.
- Marketing draft generation.
- Order collection.
- Owner approval.
- Order saving.
- Owner rejection.
- CSV verification.
- Agent activity logging.

Working-hours test: Update the status in `tests/tests.csv` after verification.

## Important Notes

- This is a workshop demonstration, not a production bakery system.
- Menu prices and working hours are sample data.
- Owner approval is collected through terminal input.
- Orders are stored in a CSV file.
- Marketing posts are drafted but not published.
- Payment and delivery policies require owner confirmation.
