🛡️ AI Safety Gateway
AI Safety Gateway is a secure GenAI application that protects Large Language Models using multiple guardrails. It prevents unsafe inputs, protects sensitive information, validates model outputs, and provides a security dashboard for monitoring AI interactions.

#Features:

Prompt Injection Detection
Toxicity Detection
Domain Restriction
PII Detection & Masking
Output Safety Validation
Hallucination Monitoring
Security Logging
Security Dashboard

#Tech Stack:

Python
Streamlit
Ollama (Ministral-3:3B)
Microsoft Presidio
Detoxify
Pandas
Plotly

#How It Works:

User submits a query.
Input guardrails check for:
Prompt injection
Toxic content
Domain violations
Sensitive information
The query is sent to the LLM.
Output guardrails validate the response.
Security events are logged and displayed on the dashboard.

#Run the Project

Run the application:
streamlit run app.py