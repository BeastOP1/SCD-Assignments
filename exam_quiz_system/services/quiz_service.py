"""Creates quizzes from the question bank."""

from models.quiz import Quiz
from services.question_service import QuestionService
from utils.randomizer import pick_random


class QuizService:
    """Generates randomized quizzes, optionally for one topic."""

    def __init__(self, question_service: QuestionService):
        self._question_service = question_service

    def count_available(self, subject: str = "", topic: str = "") -> int:
        """Return how many questions a quiz could use."""
        return len(self._question_service.search(subject=subject,
                                                 topic=topic))

    def generate_quiz(self, question_count: int, subject: str = "",
                      topic: str = "") -> Quiz:
        """Return a quiz of up to `question_count` random questions."""
        questions = self._question_service.search(subject=subject,
                                                  topic=topic)
        return Quiz(pick_random(questions, question_count))
