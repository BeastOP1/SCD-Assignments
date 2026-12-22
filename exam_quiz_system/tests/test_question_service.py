"""Tests for managing the question bank."""

import pytest

from exceptions.custom_exceptions import (
    InvalidQuestionError,
    QuestionNotFoundError,
    StorageError,
    TopicInUseError,
)
from services.question_service import QuestionService


def test_added_question_survives_a_restart(question_service, storage,
                                           topic_service, make_data):
    added = question_service.add(make_data())
    reloaded = QuestionService(storage, topic_service)
    assert reloaded.get("q1").to_dict() == added.to_dict()


def test_adding_creates_topic_and_reuses_its_spelling(
        question_service, topic_service, make_data):
    question_service.add(make_data("One"))
    second = question_service.add(
        make_data("Two", subject="PYTHON", topic="types"))
    assert (second.subject, second.topic) == ("Python", "Types")
    assert len(topic_service.subjects) == 1


def test_ids_are_unique_after_delete(question_service, make_data):
    for text in ("One", "Two", "Three"):
        question_service.add(make_data(text))
    question_service.delete("Q1")
    assert question_service.add(make_data("Four")).question_id == "Q4"


def test_invalid_question_changes_nothing(question_service, topic_service,
                                          make_data):
    with pytest.raises(InvalidQuestionError):
        question_service.add(make_data(text=""))
    assert question_service.search() == []
    assert topic_service.subjects == []


def test_duplicate_is_rejected_only_in_same_topic(question_service,
                                                  make_data):
    question_service.add(make_data("Same text"))
    with pytest.raises(InvalidQuestionError):
        question_service.add(make_data(" same  TEXT "))
    question_service.add(make_data("Same text", topic="Other"))
    assert len(question_service.search()) == 2


def test_update(question_service, make_data):
    question_service.add(make_data())
    question_service.update("Q1", {"text": "New text", "is_true": False})
    question = question_service.get("Q1")
    assert question.text == "New text"
    assert question.check_answer("F")


def test_invalid_update_keeps_the_old_version(question_service, make_data):
    question_service.add(make_data("One"))
    question_service.add(make_data("Two"))
    for changes in ({"difficulty": "extreme"}, {"text": "Two"}):
        with pytest.raises(InvalidQuestionError):
            question_service.update("Q1", changes)
    assert question_service.get("Q1").text == "One"


@pytest.mark.parametrize("action", ["get", "delete"])
def test_unknown_id(question_service, action):
    with pytest.raises(QuestionNotFoundError):
        getattr(question_service, action)("Q99")


@pytest.mark.parametrize("filters, expected", [
    ({}, ["Loops repeat", "Lists grow"]),
    ({"keyword": "LOOP"}, ["Loops repeat"]),
    ({"keyword": "basics"}, ["Lists grow"]),
    ({"topic": "flow"}, ["Loops repeat"]),
    ({"subject": "Python", "topic": "Types"}, ["Lists grow"]),
    ({"keyword": "nothing"}, []),
])
def test_search(question_service, make_data, filters, expected):
    question_service.add(make_data("Loops repeat", topic="Flow"))
    question_service.add(make_data("Lists grow", tags=["Basics"]))
    found = question_service.search(**filters)
    assert [question.text for question in found] == expected


def test_add_many_skips_bad_records(question_service, make_data):
    added, problems = question_service.add_many([
        (2, make_data("One")),
        (3, make_data("")),
        (4, make_data("one")),
        (5, make_data("Two")),
    ])
    assert added == 2
    assert [problem.split(":")[0] for problem in problems] == [
        "Line 3", "Line 4"]


def test_topic_with_questions_cannot_be_deleted(question_service,
                                                topic_service, make_data):
    question_service.add(make_data())
    with pytest.raises(TopicInUseError):
        question_service.delete_topic("Python", "Types")
    question_service.delete("Q1")
    question_service.delete_topic("Python", "Types")
    assert topic_service.subjects == []


def test_failed_save_changes_nothing(question_service, storage, make_data,
                                     monkeypatch):
    def fail(_records):
        raise StorageError("Disk full")

    monkeypatch.setattr(storage, "save_questions", fail)
    with pytest.raises(StorageError):
        question_service.add(make_data())
    assert question_service.search() == []


def test_invalid_saved_questions_are_reported(storage, topic_service,
                                              make_data):
    for records in ([{"id": "Q1"}], [make_data("One", id="Q1"),
                                     make_data("Two", id="q1")]):
        storage.save_questions(records)
        with pytest.raises(StorageError):
            QuestionService(storage, topic_service)
