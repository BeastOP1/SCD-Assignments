"""Menu navigation: connects user choices to the services."""

from exam_quiz_system.models.quiz import QuizAttempt
from exam_quiz_system.services.quiz_service import QuizService
from exam_quiz_system.ui import cli


class MenuHandler:
    """Runs the main menu and starts the chosen action."""

    def __init__(self, quiz_service: QuizService):
        self._quiz_service = quiz_service

    def run(self) -> None:
        """Show the main menu until the user exits."""
        while True:
            cli.show("\n=== Exam/Quiz Preparation System ===")
            cli.show("1. Take Quiz")
            cli.show("0. Exit")
            if cli.read_choice("Choose an option: ", ["1", "0"]) == "0":
                cli.show("Goodbye!")
                return
            self.take_quiz()

    def take_quiz(self) -> None:
        """Ask for a quiz length, run the quiz and show the score."""
        available = self._quiz_service.available_count
        if available == 0:
            cli.show("There are no questions yet.")
            return

        count = cli.read_number(f"How many questions (1-{available})? ",
                                1, available)
        quiz = self._quiz_service.generate_quiz(count)
        attempt = QuizAttempt(quiz)

        for number, question in enumerate(quiz.questions, start=1):
            cli.show_question(number, question)
            answer = cli.read_answer(question)
            cli.show_result(question, attempt.record_answer(question, answer))

        cli.show(f"\nYou scored {attempt.score}/{attempt.total} "
                 f"({attempt.percentage:.0f}%)")
