"""Fixtures shared by all test files."""

import pytest

from models.question import (
    MCQQuestion,
    ShortAnswerQuestion,
    TrueFalseQuestion,
)
from services.question_service import QuestionService
from services.quiz_service import QuizService
from services.storage_service import StorageService
from services.topic_service import TopicService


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


@pytest.fixture
def storage(tmp_path):
    """Storage in an empty temporary folder, never the real data."""
    return StorageService(tmp_path)


@pytest.fixture
def topic_service(storage):
    return TopicService(storage)


@pytest.fixture
def question_service(storage, topic_service):
    return QuestionService(storage, topic_service)


@pytest.fixture
def quiz_service(question_service):
    return QuizService(question_service)


@pytest.fixture
def make_data():
    """Return a function that builds valid true/false question fields."""
    def _make(text="Tuples are immutable", **changes):
        return {"type": "true_false", "text": text, "subject": "Python",
                "topic": "Types", "is_true": True, **changes}
    return _make
