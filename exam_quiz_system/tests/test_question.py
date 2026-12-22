"""Tests for the question types."""

import pytest

from exceptions.custom_exceptions import InvalidQuestionError
from models.question import Question, TrueFalseQuestion
from models.question_factory import create_question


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


@pytest.mark.parametrize("name", ["mcq", "true_false", "short_answer"])
def test_factory_rebuilds_question_from_its_data(name, request):
    question = request.getfixturevalue(name)
    rebuilt = create_question(question.to_dict())
    assert type(rebuilt) is type(question)
    assert rebuilt.to_dict() == question.to_dict()


MCQ_DATA = {"id": "Q1", "type": "mcq", "text": "Pick", "topic": "Any",
            "options": ["a", "b"], "correct_index": 0}


@pytest.mark.parametrize("changes", [
    {"id": None},
    {"text": "   "},
    {"text": 5},
    {"topic": ""},
    {"subject": ""},
    {"difficulty": "extreme"},
    {"explanation": None},
    {"tags": "not a list"},
    {"type": "essay"},
    {"options": ["only one"]},
    {"options": ["a", " "]},
    {"options": [str(number) for number in range(27)]},
    {"correct_index": -1},
    {"correct_index": 2},
    {"correct_index": True},
    {"unknown_field": 1},
    {"type": "true_false"},
])
def test_invalid_mcq_data_is_rejected(changes):
    with pytest.raises(InvalidQuestionError):
        create_question({**MCQ_DATA, **changes})


@pytest.mark.parametrize("data", [
    "not a dictionary",
    {"id": "Q1", "type": "true_false", "text": "x", "topic": "y",
     "is_true": "yes"},
    {"id": "Q1", "type": "short_answer", "text": "x", "topic": "y",
     "accepted_answers": []},
])
def test_other_invalid_data_is_rejected(data):
    with pytest.raises(InvalidQuestionError):
        create_question(data)
