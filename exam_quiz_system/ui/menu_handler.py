"""Main menu: connects user choices to the services."""

from typing import Tuple

from models.quiz import QuizAttempt
from services.question_service import QuestionService
from services.quiz_service import QuizService
from services.topic_service import TopicService
from ui import cli
from ui.menu import run_menu
from ui.question_menu import QuestionMenu
from ui.topic_menu import TopicMenu


class MenuHandler:
    """Runs the main menu and starts the chosen action."""

    def __init__(self, question_service: QuestionService,
                 topic_service: TopicService, quiz_service: QuizService):
        self._topic_service = topic_service
        self._quiz_service = quiz_service
        self._question_menu = QuestionMenu(question_service)
        self._topic_menu = TopicMenu(topic_service, question_service)

    def run(self) -> None:
        """Show the main menu until the user exits."""
        run_menu("Exam/Quiz Preparation System", [
            ("Take Quiz", self._take_quiz),
            ("Question Bank", self._question_menu.run),
            ("Topics", self._topic_menu.run),
        ], exit_label="Exit")
        cli.show("Goodbye!")

    def _take_quiz(self) -> None:
        """Ask for a topic and length, run the quiz and show the score."""
        if self._quiz_service.count_available() == 0:
            cli.show("There are no questions yet.")
            return

        subject, topic = self._choose_topic()
        available = self._quiz_service.count_available(subject, topic)
        count = cli.read_number(f"How many questions (1-{available})? ",
                                1, available)
        quiz = self._quiz_service.generate_quiz(count, subject, topic)
        attempt = QuizAttempt(quiz)

        for number, question in enumerate(quiz.questions, start=1):
            cli.show_question(number, question)
            answer = cli.read_answer(question)
            cli.show_result(question, attempt.record_answer(question, answer))

        cli.show(f"\nYou scored {attempt.score}/{attempt.total} "
                 f"({attempt.percentage:.0f}%)")

    def _choose_topic(self) -> Tuple[str, str]:
        """Return the chosen subject and topic; blank means all."""
        choices = [("", "")]
        labels = ["All topics"]
        for subject in self._topic_service.subjects:
            for topic in subject.topics:
                if self._quiz_service.count_available(subject.name,
                                                      topic.name):
                    choices.append((subject.name, topic.name))
                    labels.append(f"{subject.name} > {topic.name}")
        return choices[cli.choose("Quiz topic:", labels)]
