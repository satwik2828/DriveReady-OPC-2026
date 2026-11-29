# Day 2 -- Conversation Memory & Error Handling

## 1. Objective

Extend the Sathemmatalli Sea Foods AI Assistant so it can maintain
context across multiple customer messages, limit conversation history
and handle API errors without crashing.

## 2. Concepts Implemented

-   Short-term conversation memory using a Python list.
-   Message roles: `system`, `user` and `assistant`.
-   Follow-up question and conversation-context handling.
-   Conversation history trimming.
-   API exception handling using `try-except`.
-   Clear separation between conversational order estimates and actual
    order processing.

## 3. Implementation

### `chatbot.py`

A new file was created to manage the interactive chatbot.

Key elements:

-   A conversation list stores the system prompt and messages exchanged
    with the customer.
-   Each customer question and AI response is added to the conversation.
-   The conversation history is sent to the Groq API with each request.
-   `MAX_HISTORY_MESSAGES = 10` limits retained conversation messages.
-   The system prompt is preserved while older messages are removed.
-   A `try-except` block catches API errors and returns a friendly
    message.

### `prompts.py`

The business rules were strengthened to ensure the assistant does not
claim that an order was forwarded, submitted, saved or placed. The
current prototype cannot perform those actions; order requests must be
handled by the vendor.

## 4. Experiments and Results

### A. Conversation Memory

Asked about prawns, then crab, and followed up with:

"Which one is cheaper?"

**Result:** The assistant correctly compared crab at ₹350/kg with prawns
at ₹400/kg.

**Status:** Passed.

### B. Multi-turn Order Calculation

Conversation: - Requested 2 kg of prawns. - Asked for the total cost. -
Added 1 kg of crab. - Asked for the total bill.

Calculation: - Prawns: 2 × ₹400 = ₹800 - Crab: 1 × ₹350 = ₹350 -
**Total: ₹1,150**

**Result:** The assistant retained the quantities and calculated the
total correctly. No real order was created or saved.

**Status:** Passed.

### C. Conversation History Limit

Configured:

`MAX_HISTORY_MESSAGES = 10`

The message count printed before each API request increased as the
conversation grew, then stabilized at 12.

This is expected: the request contains the system prompt, the 10
retained conversation messages and the new user message. After the
response, history trimming keeps the system prompt and the latest 10
conversation messages.

**Result:** History trimming worked as intended.

**Status:** Passed.

### D. API Error Handling

Temporarily changed the model name to:

`invalid-model-for-testing`

The API returned a 404 error because the model did not exist or was
inaccessible.

The `except` block caught the error and displayed:

`Sorry, something went wrong. Please try again.`

The chatbot remained running instead of crashing. The original model
setting was restored after testing.

**Status:** Passed.

## 5. Learning Outcomes

Through Day 2, I learned:

1.  How to maintain short-term conversation memory using Python lists.
2.  How message roles provide context to an LLM.
3.  How an assistant handles follow-up questions.
4.  How to limit conversation history to control the amount of context
    sent to the API.
5.  How to handle API failures using `try-except`.
6.  Why an assistant must not claim to perform actions that are not
    implemented.

## 6. Current Limitations

Conversation memory exists only while the Python program is running. It
is not stored permanently and is lost when the chatbot exits.

The assistant can discuss order quantities and calculate estimated
costs, but it cannot create, save or forward orders. The prices and
inventory quantities are demonstration data and must be verified with
the vendor.

## 7. Conclusion

Day 2 added short-term conversation memory, context-aware responses,
history limits and API error handling to the Sathemmatalli Sea Foods AI
Assistant.

**Next:** Day 3 -- LangChain and Structured Conversation Chains.
