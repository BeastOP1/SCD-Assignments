

from typing import List, Optional, Tuple

from exceptions.custom_exceptions import InvalidTopicError, StorageError
from models.subject import Subject
from models.topic import Topic
from services.storage_service import StorageService


class TopicService:
    """Keeps the Subject -> Topic hierarchy and saves changes."""

    def __init__(self, storage: StorageService):
        self._storage = storage
        self._subjects: List[Subject] = []
        try:
            for record in storage.load_topics():
                for topic_name in record["topics"]:
                    self._add(record["name"], topic_name)
        except (KeyError, TypeError, AttributeError) as error:
            raise StorageError("The saved topics are not valid.") from error

    @property
    def subjects(self) -> List[Subject]:
        """Copy of the list of subjects."""
        return list(self._subjects)

    def resolve_names(self, subject: str, topic: str) -> Tuple[str, str]:
        """Return the existing spelling of the names, if there is one.

        This stops "python" and "Python" becoming two subjects.
        """
        found_subject = self._find_subject(subject.strip())
        if found_subject is None:
            return subject.strip(), topic.strip()
        found_topic = found_subject.find_topic(topic.strip())
        topic_name = found_topic.name if found_topic else topic.strip()
        return found_subject.name, topic_name

    def add_topic(self, subject: str, topic: str) -> None:
        """Add a topic, creating its subject if needed."""
        subject, topic = self.resolve_names(subject, topic)
        if not subject or not topic:
            raise InvalidTopicError("Subject and topic cannot be empty.")
        if self._exists(subject, topic):
            raise InvalidTopicError(
                f"{subject} already has a topic called {topic}.")
        self._add(subject, topic)
        self._save()

    def ensure_topics(self, names: List[Tuple[str, str]]) -> None:
        """Add any (subject, topic) pairs that do not exist yet."""
        missing = [pair for pair in names if not self._exists(*pair)]
        for subject, topic in missing:
            if not self._exists(subject, topic):
                self._add(subject, topic)
        if missing:
            self._save()

    def delete_topic(self, subject: str, topic: str) -> None:
        """Delete a topic, and its subject if no topics are left."""
        found_subject = self._find_subject(subject)
        found_topic = found_subject and found_subject.find_topic(topic)
        if not found_topic:
            raise InvalidTopicError(f"There is no topic {subject} > {topic}.")
        found_subject.remove_topic(found_topic)
        if not found_subject.topics:
            self._subjects.remove(found_subject)
        self._save()

    def _find_subject(self, name: str) -> Optional[Subject]:
        for subject in self._subjects:
            if subject.name.casefold() == name.casefold():
                return subject
        return None

    def _exists(self, subject: str, topic: str) -> bool:
        found = self._find_subject(subject)
        return found is not None and found.find_topic(topic) is not None

    def _add(self, subject_name: str, topic_name: str) -> None:
        subject = self._find_subject(subject_name)
        if subject is None:
            subject = Subject(subject_name)
            self._subjects.append(subject)
        subject.add_topic(Topic(topic_name))

    def _save(self) -> None:
        self._storage.save_topics([
            {"name": subject.name,
             "topics": [topic.name for topic in subject.topics]}
            for subject in self._subjects])
