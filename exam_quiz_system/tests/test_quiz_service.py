"""Tests for quiz generation and scoring."""

import pytest

from models.quiz import Quiz, QuizAttempt


@pytest.mark.parametrize("requested, expected", [
    (0, 0), (1, 1), (3, 3), (10, 3),
])
def test_generate_quiz_length(quiz_service, question_service, make_data,
                              requested, expected):
    for text in ("One", "Two", "Three"):
        question_service.add(make_data(text))
    quiz = quiz_service.generate_quiz(requested)
    assert len(quiz) == expected
    assert len({q.question_id for q in quiz.questions}) == expected


def test_generate_quiz_for_one_topic(quiz_service, question_service,
                                     make_data):
    question_service.add(make_data("One"))
    question_service.add(make_data("Two", topic="Loops"))
    assert quiz_service.count_available("Python", "Loops") == 1
    quiz = quiz_service.generate_quiz(5, "Python", "Loops")
    assert [question.text for question in quiz.questions] == ["Two"]


def test_empty_question_bank(quiz_service):
    assert quiz_service.count_available() == 0
    assert len(quiz_service.generate_quiz(5)) == 0


def test_attempt_scores_mixed_question_types(mcq, true_false, short_answer):
    attempt = QuizAttempt(Quiz([mcq, true_false, short_answer]))
    assert attempt.record_answer(mcq, "b") is True
    assert attempt.record_answer(true_false, "F") is False
    assert attempt.record_answer(short_answer, "karachi") is True
    assert (attempt.score, attempt.total) == (2, 3)
    assert attempt.percentage == pytest.approx(66.67, abs=0.01)


def test_empty_attempt_has_zero_percentage():
    assert QuizAttempt(Quiz([])).percentage == 0.0
