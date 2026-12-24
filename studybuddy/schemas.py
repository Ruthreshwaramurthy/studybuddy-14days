from pydantic import BaseModel, Field
from studybuddy.llm import get_llm

class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")

class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]

class QuizQuestion(BaseModel):
    question: str = Field(description="A clear question based on the learning topic.")
    options: list[str] = Field(
        min_length=4,
        max_length=4,
        description="A list of possible answers, including one correct answer and plausible incorrect answers."
    )
    correct_option: int = Field(
        description="The zero-based index of the correct answer in the options list. For example, 0 represents the first option."
    )

class QuizSet(BaseModel):
    topic: str
    quizzes: list[QuizQuestion]

# card_maker = get_llm().with_structured_output(FlashcardSet)
# result = card_maker.invoke("Make 5 beginner flashcards about prompt templates.")

# for card in result.cards:
#     print("Q:", card.question)
#     print("A:", card.answer, "\n")

# quizmaker = get_llm().with_structured_output(QuizSet)
# quizzes = quizmaker.invoke("Make 3 beginner quiz about prompt templates")

# print("Topic:", quizzes.topic)
# for quiz in quizzes.quizzes:
#     print("Q:", quiz.question)
#     print("O:", quiz.options, "\n")
#     print("A:", quiz.correct_option, "\n")

# score = 0

# for i, quiz in enumerate(quizzes.quizzes, start=1):
#     print(f"\nQ{i}: {quiz.question}")

#     for index, option in enumerate(quiz.options):
#         print(f"{index}. {option}")

#     answer = int(input("Your answer (0-3): "))

#     if answer == quiz.correct_option:
#         print("Correct!")
#         score += 1
#     else:
#         print("Incorrect!")
#         print("Correct answer:", quiz.options[quiz.correct_option])

# print(f"\nFinal score: {score}/{len(quizzes.quizzes)}")