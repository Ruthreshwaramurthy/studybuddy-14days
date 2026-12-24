from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

llm = get_llm()

# explain = ChatPromptTemplate.from_messages([
#     ("system", "You explain topics to a {level} learner in under 120 words."),
#     ("human", "Explain {topic}."),
# ])
# explain_chain = explain | llm | StrOutputParser()
# print(explain_chain.invoke({"level": "school", "topic": "embeddings"}))

# # Step 2 of the workflow: explanation -> revision points
# points = ChatPromptTemplate.from_template(
#     "Turn this into 3 short revision bullet points:\n\n{text}"
# )
# study_chain = explain_chain | (lambda text: {"text": text}) | points | llm | StrOutputParser()

# topics = [{"level": "college", "topic": t} for t in ["tokens", "temperature", "context window"]]
# for result in study_chain.batch(topics):
#     print(result, "\n---")


def make_flashcards(topic: str):
    flashCardPrompt = ChatPromptTemplate.from_template(
        "Make 5 beginner flashcards about {topic}"
    )

    flashCardsChain = flashCardPrompt | get_llm().with_structured_output(FlashcardSet)
    flashCards = flashCardsChain.invoke({"topic": topic})
    return flashCards

def make_quizzes(topic: str):
    quizPrompt = ChatPromptTemplate.from_template(
        "Make 5 beginner quiz about {topic}"
    )

    quizChain = quizPrompt | get_llm().with_structured_output(QuizSet)
    quizzes = quizChain.invoke({"topic": topic})
    return quizzes

flashcards = make_flashcards("React")
for card in flashcards.cards:
        print("Q:", card.question)
        print("A:", card.answer, "\n")

quizzes = make_quizzes("React")
for quiz in quizzes.quizzes:
        print("Q:", quiz.question)
        print("O", quiz.options, "\n")
        print("C", quiz.correct_option, "\n")