"""Tests for quiz generation and scoring."""

import pytest

from exam_quiz_system.models.quiz import Quiz, QuizAttempt
from exam_quiz_system.services.quiz_service import QuizService


@pytest.mark.parametrize("requested, expected", [
    (0, 0), (1, 1), (3, 3), (10, 3),
])
def test_generate_quiz_length(mcq, true_false, short_answer,
                              requested, expected):
    service = QuizService([mcq, true_false, short_answer])
    quiz = service.generate_quiz(requested)
    assert len(quiz) == expected
    assert len({q.question_id for q in quiz.questions}) == expected


def test_generate_quiz_keeps_question_bank_order(mcq, true_false,
                                                 short_answer):
    bank = [mcq, true_false, short_answer]
    QuizService(bank).generate_quiz(3)
    assert bank == [mcq, true_false, short_answer]


def test_empty_question_bank():
    service = QuizService([])
    assert service.available_count == 0
    assert len(service.generate_quiz(5)) == 0


def test_attempt_scores_mixed_question_types(mcq, true_false, short_answer):
    attempt = QuizAttempt(Quiz([mcq, true_false, short_answer]))
    assert attempt.record_answer(mcq, "b") is True
    assert attempt.record_answer(true_false, "F") is False
    assert attempt.record_answer(short_answer, "karachi") is True
    assert (attempt.score, attempt.total) == (2, 3)
    assert attempt.percentage == pytest.approx(66.67, abs=0.01)


def test_empty_attempt_has_zero_percentage():
    assert QuizAttempt(Quiz([])).percentage == 0.0
