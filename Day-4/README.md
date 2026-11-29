# Day 4 – Tools, Structured Output and Google Sheets

## Project
**Sathemmatalli Sea Foods – AI Assistant**

## Objective
Build a tool-calling AI agent using LangChain and Groq, validate customer order details using Pydantic, and explore Google Sheets integration.

## 1. Tools Implemented

Three Python tools were created using LangChain's `@tool` decorator.

- `get_price`: Retrieves seafood prices from the business inventory.
- `check_stock`: Checks available seafood quantities.
- `calculate_total`: Calculates the total price based on item price and quantity.

## 2. AI Agent

Used LangChain's `create_agent()` to connect the Groq LLM with the three tools.

The agent can:
- Answer seafood price questions.
- Check stock availability.
- Calculate order totals.
- Handle unknown seafood items without inventing prices.

## 3. Structured Output with Pydantic

Created a `SeafoodOrder` model in `order_model.py`.

Fields:
- `customer_name`
- `seafood_name`
- `quantity_kg`

Validation rules:
- Customer name must contain at least two characters.
- Seafood must exist in the supplied inventory.
- Quantity must be greater than zero.

## 4. Groq Structured Output

Used `with_structured_output(SeafoodOrder)` to extract customer requests into validated Python objects.

Test example:

```text
customer_name='Ravi'
seafood_name='Crab'
quantity_kg=2.0
```

Calculated total: ₹700.

## 5. Google Sheets Integration

Studied Google Sheets integration using `gspread` and `append_row()`.

Installed:
- gspread
- google-auth

The actual Google Sheets connection and order-saving functionality are not implemented yet.

## Technologies Used

- Python
- LangChain
- LangChain-Groq
- Groq API
- Pydantic
- Google Sheets concepts
- PowerShell
- Antigravity IDE

## Project Status

Completed:
- Three LangChain tools
- Tool-calling AI agent
- Pydantic order validation
- Groq structured output
- Local testing

Pending:
- Google Sheets authentication
- Actual order logging
- End-to-end order workflow

**Note:** The assistant does not currently place or save customer orders.
