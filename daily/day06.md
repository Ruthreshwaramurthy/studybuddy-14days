## Conversation History & Trimming

### Cloud LLM (Groq)
- Sent entire conversation history with every `llm.invoke(history)`.
- Encountered a 413 error (8,037 tokens requested vs 8,000 TPM limit).
- Learned that sending full history repeatedly increases token usage.

### Local LLM (Llama)
- Repeated the experiment using a locally downloaded model.
- Tested whether it could remember my name, country of origin and education.
- Observed that it couldn't recall some earlier information when it was no longer included in the history.
- Local models still have context window limitations.

**Key takeaway:** LLMs are stateless by default. Conversation history provides context, and trimming controls how much history is sent with each request.