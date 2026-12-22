

from typing import Any, Dict, List, Tuple

from exceptions.custom_exceptions import (
    InvalidQuestionError,
    QuestionNotFoundError,
    StorageError,
    TopicInUseError,
)
from models.question import Question
from models.question_factory import create_question
from services.storage_service import StorageService
from services.topic_service import TopicService


class QuestionService:
    """Creates, finds, edits and deletes questions, saving each change."""

    def __init__(self, storage: StorageService, topic_service: TopicService):
        self._storage = storage
        self._topic_service = topic_service
        self._questions = self._load()
        self._add_missing_topics(self._questions)

    def get(self, question_id: str) -> Question:
        """Return the question with this ID, ignoring letter case."""
        for question in self._questions:
            if question.question_id.casefold() == (
                    question_id.strip().casefold()):
                return question
        raise QuestionNotFoundError(f"There is no question {question_id!r}.")

    def search(self, keyword: str = "", subject: str = "",
               topic: str = "") -> List[Question]:
        """Return questions matching every filter that is not blank.

        The keyword is looked up in the question text and tags.
        """
        def matches(question: Question) -> bool:
            searchable = " ".join([question.text] + question.tags)
            return (keyword.strip().casefold() in searchable.casefold()
                    and subject.casefold() in ("", question.subject.casefold())
                    and topic.casefold() in ("", question.topic.casefold()))

        return [question for question in self._questions if matches(question)]

    def add(self, data: Dict[str, Any]) -> Question:
        """Create a question from its fields; the ID is chosen here."""
        question = self._build(data, self._next_id(self._questions))
        if self._is_duplicate(question, self._questions):
            raise InvalidQuestionError(
                f"This question already exists in {question.topic}.")
        self._replace_all(self._questions + [question])
        return question

    def add_many(self, records: List[Tuple[int, Dict[str, Any]]]
                 ) -> Tuple[int, List[str]]:
        """Add every valid record and save once.

        Args:
            records: Pairs of source line number and question fields.

        Returns:
            How many were added, and a message for each one skipped.
        """
        questions = list(self._questions)
        problems = []
        for line, data in records:
            try:
                question = self._build(data, self._next_id(questions))
            except InvalidQuestionError as error:
                problems.append(f"Line {line}: {error}")
                continue
            if self._is_duplicate(question, questions):
                problems.append(f"Line {line}: This question already exists.")
                continue
            questions.append(question)

        added = len(questions) - len(self._questions)
        if added:
            self._replace_all(questions)
        return added, problems

    def update(self, question_id: str, changes: Dict[str, Any]) -> Question:
        """Change some fields of a question and return the new version."""
        current = self.get(question_id)
        updated = self._build({**current.to_dict(), **changes},
                              current.question_id)
        others = [q for q in self._questions if q is not current]
        if self._is_duplicate(updated, others):
            raise InvalidQuestionError(
                f"This question already exists in {updated.topic}.")
        self._replace_all([updated if question is current else question
                           for question in self._questions])
        return updated

    def delete(self, question_id: str) -> None:
        """Remove a question from the bank."""
        target = self.get(question_id)
        self._replace_all([question for question in self._questions
                           if question is not target])

    def delete_topic(self, subject: str, topic: str) -> None:
        """Delete a topic, but only if it has no questions."""
        count = len(self.search(subject=subject, topic=topic))
        if count:
            raise TopicInUseError(
                f"{topic} still has {count} question(s). Delete or move "
                "them first.")
        self._topic_service.delete_topic(subject, topic)

    def _load(self) -> List[Question]:
        try:
            questions = [create_question(record)
                         for record in self._storage.load_questions()]
        except InvalidQuestionError as error:
            raise StorageError(
                f"The saved questions are not valid: {error}") from error
        ids = {question.question_id.casefold() for question in questions}
        if len(ids) != len(questions):
            raise StorageError("Two saved questions have the same ID.")
        return questions

    def _build(self, data: Dict[str, Any], question_id: str) -> Question:
        """Validate the fields and use existing topic spellings."""
        question = create_question({**data, "id": question_id})
        subject, topic = self._topic_service.resolve_names(
            question.subject, question.topic)
        return create_question(
            {**question.to_dict(), "subject": subject, "topic": topic})

    def _replace_all(self, questions: List[Question]) -> None:
        """Save first, so memory never holds changes that failed to save."""
        self._storage.save_questions(
            [question.to_dict() for question in questions])
        self._questions = questions
        self._add_missing_topics(questions)

    def _add_missing_topics(self, questions: List[Question]) -> None:
        self._topic_service.ensure_topics(
            [(question.subject, question.topic) for question in questions])

    @staticmethod
    def _is_duplicate(question: Question, others: List[Question]) -> bool:
        def key(item: Question) -> Tuple[str, str, str]:
            return (item.subject.casefold(), item.topic.casefold(),
                    " ".join(item.text.split()).casefold())

        return key(question) in [key(other) for other in others]

    @staticmethod
    def _next_id(questions: List[Question]) -> str:
        numbers = [int(question.question_id[1:]) for question in questions
                   if question.question_id[1:].isdecimal()]
        return f"Q{max(numbers, default=0) + 1}"
