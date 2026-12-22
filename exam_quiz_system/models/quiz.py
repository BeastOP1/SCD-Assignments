"""A quiz and a student's attempt at it."""

from typing import List

from exam_quiz_system.models.question import Question


class Quiz:
    """An ordered set of questions to be answered."""

    def __init__(self, questions: List[Question]):
        self._questions = list(questions)

    @property
    def questions(self) -> List[Question]:
        """Copy of the questions, in the order they are asked."""
        return list(self._questions)

    def __len__(self) -> int:
        return len(self._questions)


class QuizAttempt:
    """Grades the answers given to a quiz and keeps the score."""

    def __init__(self, quiz: Quiz):
        self._quiz = quiz
        self._score = 0

    @property
    def score(self) -> int:
        """Number of correct answers so far."""
        return self._score

    @property
    def total(self) -> int:
        """Number of questions in the quiz."""
        return len(self._quiz)

    @property
    def percentage(self) -> float:
        """Score as a percentage, or 0.0 for an empty quiz."""
        if self.total == 0:
            return 0.0
        return self._score / self.total * 100

    def record_answer(self, question: Question, answer: str) -> bool:
        """Grade an answer, update the score and return the result."""
        is_correct = question.check_answer(answer)
        if is_correct:
            self._score += 1
        return is_correct
