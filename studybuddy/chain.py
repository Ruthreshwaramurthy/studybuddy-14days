from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()

explain = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])
explain_chain = explain | llm | StrOutputParser()
print(explain_chain.invoke({"level": "school", "topic": "embeddings"}))

# Step 2 of the workflow: explanation -> revision points
points = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points:\n\n{text}"
)
study_chain = explain_chain | (lambda text: {"text": text}) | points | llm | StrOutputParser()

topics = [{"level": "college", "topic": t} for t in ["tokens", "temperature", "context window"]]
for result in study_chain.batch(topics):
    print(result, "\n---")