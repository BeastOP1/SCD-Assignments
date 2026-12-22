"""Tests for the question types."""

import pytest

from exam_quiz_system.data.sample_questions import SAMPLE_QUESTIONS
from exam_quiz_system.models.question import Question, TrueFalseQuestion


def test_question_is_abstract():
    with pytest.raises(TypeError):
        Question("Q1", "Text", "Topic")


def test_common_properties(short_answer):
    assert short_answer.question_id == "S1"
    assert short_answer.text == "Largest city in Pakistan?"
    assert short_answer.topic == "Geography"
    assert short_answer.difficulty == "medium"
    assert short_answer.explanation == "By population."


@pytest.mark.parametrize("answer, accepted, correct", [
    ("B", True, True),
    (" b ", True, True),
    ("A", True, False),
    ("C", True, False),
    ("D", False, False),
    ("AB", False, False),
    ("", False, False),
])
def test_mcq_answers(mcq, answer, accepted, correct):
    assert mcq.accepts(answer) is accepted
    assert mcq.check_answer(answer) is correct


def test_mcq_display(mcq):
    assert mcq.choices == ["A) one", "B) two", "C) three"]
    assert mcq.correct_answer == "B) two"
    assert mcq.answer_format == "A, B, C"


@pytest.mark.parametrize("answer, accepted, correct", [
    ("T", True, True),
    (" true ", True, True),
    ("f", True, False),
    ("FALSE", True, False),
    ("yes", False, False),
    ("", False, False),
])
def test_true_false_answers(true_false, answer, accepted, correct):
    assert true_false.accepts(answer) is accepted
    assert true_false.check_answer(answer) is correct


def test_false_statement():
    question = TrueFalseQuestion("T2", "2 + 2 = 5", "Numbers", False)
    assert question.check_answer("F")
    assert not question.check_answer("T")
    assert question.correct_answer == "False"


@pytest.mark.parametrize("answer, accepted, correct", [
    ("Karachi", True, True),
    ("  KARACHI   city ", True, True),
    ("Lahore", True, False),
    ("   ", False, False),
])
def test_short_answers(short_answer, answer, accepted, correct):
    assert short_answer.accepts(answer) is accepted
    assert short_answer.check_answer(answer) is correct


def test_short_answer_display(short_answer):
    assert short_answer.choices == []
    assert short_answer.correct_answer == "Karachi / Karachi City"


def test_sample_questions_have_unique_ids():
    ids = [question.question_id for question in SAMPLE_QUESTIONS]
    assert len(ids) == len(set(ids))


@pytest.mark.parametrize("question", SAMPLE_QUESTIONS,
                         ids=lambda question: question.question_id)
def test_sample_questions_can_be_displayed(question):
    assert question.text
    assert question.correct_answer
