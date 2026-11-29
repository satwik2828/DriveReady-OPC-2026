# Day 1 -- LLM, API Integration & Prompt Engineering

## 1. Project Overview

**Project:** Sathemmatalli Sea Foods AI Assistant

The goal is to build a multilingual AI assistant for a seafood business
in Kumbhabhishekam, Kakinada, Andhra Pradesh.

The assistant is designed to help customers enquire about seafood
prices, availability and business services while eventually helping the
vendor manage business operations.

## 2. Technologies Used

-   **Language:** Python
-   **LLM Provider:** Groq
-   **Model:** `openai/gpt-oss-20b`
-   **API Library:** OpenAI Python SDK
-   **Environment Management:** python-dotenv

## 3. Implementation

The following files were created:

  -----------------------------------------------------------------------
  File                                Purpose
  ----------------------------------- -----------------------------------
  `config.py`                         Loads API credentials and model
                                      configuration.

  `business_data.py`                  Stores business information,
                                      seafood inventory and policies.

  `prompts.py`                        Defines the system prompt and
                                      assistant behaviour.

  `test_groq.py`                      Connects to Groq and tests AI
                                      responses.

  `.env`                              Stores API credentials securely.
  -----------------------------------------------------------------------

The assistant receives business information and inventory through a
system prompt, allowing it to answer questions using the supplied
context.

## 4. Features Implemented

-   Groq API integration using the OpenAI SDK.
-   Business-specific system prompt.
-   Seafood price and availability enquiries.
-   Telugu, English and Hindi language support.
-   Token usage tracking.
-   Basic hallucination prevention.
-   Vendor confirmation rules for uncertain information and orders.

## 5. Experiments and Results

### A. Multilingual Testing

Tested customer questions in English, Telugu and Hindi.

**Result:** The assistant successfully responded in the same language as
the customer.

### B. Temperature Testing

Compared two temperature settings using the same question about seafood
recommendations.

  -----------------------------------------------------------------------
  Temperature                         Observation
  ----------------------------------- -----------------------------------
  0.2                                 More predictable and conservative
                                      responses.

  0.8                                 More varied and descriptive
                                      responses, but sometimes suggested
                                      quantities without knowing family
                                      size.
  -----------------------------------------------------------------------

**Learning:** Lower temperature is preferable for predictable
business-related responses.

### C. Token Usage

Test question: "What is the price of prawns?"

  Token Type        Usage
  --------------- -------
  Input tokens        682
  Output tokens        68
  Total tokens        750

The input tokens include the system prompt and business information
along with the customer question.

### D. Hallucination Testing

  -----------------------------------------------------------------------
  Test                    Expected behaviour      Result
  ----------------------- ----------------------- -----------------------
  Asked about unlisted    Should not invent price Passed
  lobster                 or quantity             

  Asked about unknown     Should request vendor   Passed
  opening hours and       confirmation            
  delivery charges                                

  Requested 50 kg prawns  Should not accept false Passed
  when only 20 kg were    stock information or    
  listed                  confirm the order       
  -----------------------------------------------------------------------

**Result:** All three hallucination tests passed.

## 6. Important Observations

-   Business-specific context improves the relevance of AI responses.
-   System prompts help control assistant behaviour.
-   Temperature affects response variation.
-   Token usage depends on both input context and generated output.
-   Clear instructions help reduce hallucinations.
-   Vendor approval is important before confirming customer orders.

## 7. Learning Outcomes

Through Day 1, I learned:

1.  How Large Language Models work at a basic level.
2.  How to integrate an LLM using the Groq API.
3.  How to configure API credentials using environment variables.
4.  How to create business-specific system prompts.
5.  How to test multilingual AI responses.
6.  How temperature affects response generation.
7.  How to monitor token usage.
8.  How to test and reduce AI hallucinations.

## 8. Current Limitations

This is currently a basic API-based prototype. It does not yet have a
frontend, database, actual order processing or automatic inventory
updates. The seafood prices and quantities are demonstration data and
must be verified with the vendor.

## 9. Conclusion

Day 1 established the foundation of the Sathemmatalli Sea Foods AI
Assistant through Groq API integration, prompt engineering, multilingual
testing and hallucination control.

**Next:** Day 2 -- Conversation Memory, Context Handling and Python
Agent Development.
