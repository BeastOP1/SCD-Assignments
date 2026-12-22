
from services.question_service import QuestionService
from services.topic_service import TopicService
from ui import cli
from ui.menu import run_menu


class TopicMenu:
    """Lets the user list, add and delete topics."""

    def __init__(self, topic_service: TopicService,
                 question_service: QuestionService):
        self._topic_service = topic_service
        self._question_service = question_service

    def run(self) -> None:
        """Show the topic menu until the user goes back."""
        run_menu("Topics", [
            ("List topics", self._list),
            ("Add topic", self._add),
            ("Delete topic", self._delete),
        ])

    def _list(self) -> None:
        if not self._topic_service.subjects:
            cli.show("There are no topics yet.")
        for subject in self._topic_service.subjects:
            cli.show(subject.name)
            for topic in subject.topics:
                count = len(self._question_service.search(
                    subject=subject.name, topic=topic.name))
                cli.show(f"   - {topic.name} ({count} questions)")

    def _add(self) -> None:
        self._topic_service.add_topic(cli.read_text("Subject: "),
                                      cli.read_text("Topic: "))
        cli.show("Topic added.")

    def _delete(self) -> None:
        self._question_service.delete_topic(cli.read_text("Subject: "),
                                            cli.read_text("Topic: "))
        cli.show("Topic deleted.")
