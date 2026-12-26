from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()
history = [SystemMessage("You are StudyBuddy, a friendly, encouraging study assistant. You encourage the learner and ask a check-your-understanding question at the end of explanations.")]

def chat(history, user_text):
    history.append(HumanMessage(user_text))
    reply = llm.invoke(history)
    history.append(reply)                  # the AI reply goes back into history
    history = [history[0]] + history[-10:]  # keep the system message + last 10 messages
    return reply, history

# while True:
#     text = input("You: ")
#     if text.lower() in {"quit", "exit"}:
#         break
#     reply, history = chat(history, text)
#     print("StudyBuddy:", reply.content)
