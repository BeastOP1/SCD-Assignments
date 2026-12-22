"""Fixtures shared by all test files."""

import pytest

from exam_quiz_system.models.question import (
    MCQQuestion,
    ShortAnswerQuestion,
    TrueFalseQuestion,
)


@pytest.fixture
def type_answers(monkeypatch):
    """Return a function that queues up simulated keyboard input."""
    def _type(*answers):
        queue = iter(answers)
        monkeypatch.setattr("builtins.input", lambda _prompt: next(queue))
    return _type


@pytest.fixture
def mcq():
    return MCQQuestion("M1", "Pick two", "Numbers",
                       ["one", "two", "three"], 1)


@pytest.fixture
def true_false():
    return TrueFalseQuestion("T1", "Water is wet", "Science", True)


@pytest.fixture
def short_answer():
    return ShortAnswerQuestion("S1", "Largest city in Pakistan?", "Geography",
                               ["Karachi", "Karachi City"],
                               explanation="By population.")
