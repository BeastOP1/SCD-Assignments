"""Tests for subjects and topics."""

import pytest

from exceptions.custom_exceptions import InvalidTopicError, StorageError
from services.topic_service import TopicService


def names(service):
    return {subject.name: [topic.name for topic in subject.topics]
            for subject in service.subjects}


def test_add_topics_and_reload(topic_service, storage):
    topic_service.add_topic("Python", "Loops")
    topic_service.add_topic(" python ", "Types")
    assert names(topic_service) == {"Python": ["Loops", "Types"]}
    assert names(TopicService(storage)) == {"Python": ["Loops", "Types"]}


@pytest.mark.parametrize("subject, topic", [
    ("", "Loops"), ("Python", "  "), ("PYTHON", "loops"),
])
def test_blank_or_repeated_topic_is_rejected(topic_service, subject, topic):
    topic_service.add_topic("Python", "Loops")
    with pytest.raises(InvalidTopicError):
        topic_service.add_topic(subject, topic)


def test_deleting_last_topic_removes_subject(topic_service):
    topic_service.add_topic("Python", "Loops")
    topic_service.add_topic("Python", "Types")
    topic_service.delete_topic("Python", "Loops")
    assert names(topic_service) == {"Python": ["Types"]}
    topic_service.delete_topic("Python", "Types")
    assert names(topic_service) == {}


@pytest.mark.parametrize("subject, topic", [
    ("Java", "Loops"), ("Python", "Types"),
])
def test_deleting_unknown_topic_fails(topic_service, subject, topic):
    topic_service.add_topic("Python", "Loops")
    with pytest.raises(InvalidTopicError):
        topic_service.delete_topic(subject, topic)


@pytest.mark.parametrize("records", [
    ["text"], [{}], [{"name": 1, "topics": ["a", "b"]}],
])
def test_invalid_saved_topics_are_reported(storage, records):
    storage.save_topics(records)
    with pytest.raises(StorageError):
        TopicService(storage)
