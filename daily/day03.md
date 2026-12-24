## Model Comparison

I tested the same prompt — "What is generative AI? Answer in one line." — using three models.

| Model | First Run | Subsequent Runs | Quality (1–5) |
|---|---:|---:|---:|
| Groq Large (120B) | 0.5s | 0.3–0.5s | 5 |
| Groq Small (20B) | 0.5s | 0.4–0.5s | 5 |
| Local Ollama (Llama 3.2) | 11.9s | 1.0s | 4 |

### Observations

- Both Groq models performed almost equally in terms of speed and answer quality.
- The local model was much slower on its first run, probably because it needed to load into memory.
- Subsequent local runs were faster, but still slower than Groq.
- All three models provided relevant answers to the prompt.

### Conclusion

The smaller Groq model was almost as good as the larger one for this simple task. The local model also produced a good answer, but Groq was faster in my tests.