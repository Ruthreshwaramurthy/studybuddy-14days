import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

import time
from langchain_ollama import ChatOllama
# from studybuddy.llm import get_llm

load_dotenv()  # reads GROQ_API_KEY from .env

# Pick a current model from console.groq.com/docs/models
llm_provider = os.getenv("LLM_PROVIDER", "groq").lower()

def get_llm():
    if llm_provider == "local":
        return ChatOllama(model="llama3.2", num_gpu=0)
    elif llm_provider == "cloud":
        return ChatGroq(model="openai/gpt-oss-120b", temperature=.3) 
        
llm = get_llm()
# reply = llm.invoke([
#     ("system", "You are a friend who explains everything with cricket examples for absolute beginners."),
#     ("human", "Explain what an LLM is in 3 short lines."),
# ])


# models = {
#     "groq": ChatGroq(model="openai/gpt-oss-120b", temperature=.3) ,
#     "groq_small": ChatGroq(model="openai/gpt-oss-20b",temperature=0.3),
#     "local": ChatOllama(model="llama3.2")
# }
# name, model = get_llm()

# for name, model in models.items():
start = time.time()
answer = llm.invoke("What is generative AI? Answer in one line.").content
print(f"{llm_provider}: {time.time() - start:.1f}s -> {answer}")


# print(reply.content)