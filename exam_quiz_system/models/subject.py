

from typing import List, Optional

from models.topic import Topic


class Subject:
    """Groups related topics, for example "Python"."""

    def __init__(self, name: str):
        self._name = name
        self._topics: List[Topic] = []

    @property
    def name(self) -> str:
        """Name shown to the user."""
        return self._name

    @property
    def topics(self) -> List[Topic]:
        """Copy of the topics in this subject."""
        return list(self._topics)

    def find_topic(self, name: str) -> Optional[Topic]:
        """Return the topic with this name, ignoring case, or None."""
        for topic in self._topics:
            if topic.name.casefold() == name.casefold():
                return topic
        return None

    def add_topic(self, topic: Topic) -> None:
        """Add a topic to the subject."""
        self._topics.append(topic)

    def remove_topic(self, topic: Topic) -> None:
        """Remove a topic from the subject."""
        self._topics.remove(topic)
