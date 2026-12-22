"""Creates quizzes from the available questions."""

from typing import List

from exam_quiz_system.models.question import Question
from exam_quiz_system.models.quiz import Quiz
from exam_quiz_system.utils.randomizer import pick_random


class QuizService:
    """Generates randomized quizzes from a list of questions."""

    def __init__(self, questions: List[Question]):
        self._questions = list(questions)

    @property
    def available_count(self) -> int:
        """Number of questions a quiz can be built from."""
        return len(self._questions)

    def generate_quiz(self, question_count: int) -> Quiz:
        """Return a quiz of up to `question_count` random questions."""
        return Quiz(pick_random(self._questions, question_count))
