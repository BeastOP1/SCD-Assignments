
from typing import Any, Dict

from exceptions.custom_exceptions import InvalidQuestionError
from models.question import (
    MCQQuestion,
    Question,
    ShortAnswerQuestion,
    TrueFalseQuestion,
)

QUESTION_TYPES = {
    question_class.type_name: question_class
    for question_class in (MCQQuestion, TrueFalseQuestion,
                           ShortAnswerQuestion)
}


def create_question(data: Dict[str, Any]) -> Question:
    """Create a question from the format produced by `to_dict()`.

    Raises:
        InvalidQuestionError: If the type or any field is not valid.
    """
    if not isinstance(data, dict):
        raise InvalidQuestionError("Question data must have named fields.")
    fields = dict(data)
    type_name = fields.pop("type", None)
    if type_name not in QUESTION_TYPES:
        raise InvalidQuestionError(
            f"Unknown question type {type_name!r}. "
            f"Use one of: {', '.join(QUESTION_TYPES)}.")
    fields["question_id"] = fields.pop("id", None)
    try:
        return QUESTION_TYPES[type_name](**fields)
    except TypeError as error:
        raise InvalidQuestionError(
            f"Wrong or missing fields for {type_name}: {error}") from error
