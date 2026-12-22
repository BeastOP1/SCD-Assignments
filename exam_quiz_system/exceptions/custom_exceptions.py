"""Domain-specific exceptions, all based on QuizSystemError."""


class QuizSystemError(Exception):
    """Base class: catching this catches every error below."""


class InvalidQuestionError(QuizSystemError):
    """Raised when question data is missing or not valid."""


class QuestionNotFoundError(QuizSystemError):
    """Raised when no question has the requested ID."""


class InvalidTopicError(QuizSystemError):
    """Raised when a topic or subject is blank, repeated or unknown."""


class TopicInUseError(QuizSystemError):
    """Raised when deleting a topic that still has questions."""


class StorageError(QuizSystemError):
    """Raised when a file cannot be read or written."""
