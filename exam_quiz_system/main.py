"""Entry point for the Exam/Quiz Preparation System."""

from pathlib import Path

from exceptions.custom_exceptions import QuizSystemError
from services.question_service import QuestionService
from services.quiz_service import QuizService
from services.storage_service import StorageService
from services.topic_service import TopicService
from ui import cli
from ui.menu_handler import MenuHandler

DATA_DIR = Path(__file__).parent / "data"


def main(data_dir: Path = DATA_DIR) -> None:
    """Connect the layers and start the menu."""
    try:
        storage = StorageService(data_dir)
        topic_service = TopicService(storage)
        question_service = QuestionService(storage, topic_service)
    except QuizSystemError as error:
        cli.show(f"[ERROR] {error}")
        return
    MenuHandler(question_service, topic_service,
                QuizService(question_service)).run()


if __name__ == "__main__":
    main()
