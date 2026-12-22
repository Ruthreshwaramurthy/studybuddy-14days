from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # reads GROQ_API_KEY from .env

# Pick a current model from console.groq.com/docs/models
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=.3)

reply = llm.invoke([
    ("system", "You are a friend who explains everything with cricket examples for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines."),
])
print(reply.content)