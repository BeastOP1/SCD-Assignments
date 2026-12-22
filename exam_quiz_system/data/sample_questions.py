"""Built-in questions, used until questions are loaded from JSON."""

from models.question import (
    MCQQuestion,
    ShortAnswerQuestion,
    TrueFalseQuestion,
)

SAMPLE_QUESTIONS = [
    MCQQuestion(
        "Q1", "Which keyword defines a function in Python?", "Python",
        ["func", "def", "function", "lambda"], 1, difficulty="easy"),
    MCQQuestion(
        "Q2", "Which data type stores key-value pairs?", "Python",
        ["list", "tuple", "dict", "set"], 2, difficulty="easy"),
    MCQQuestion(
        "Q3", "What does the Single Responsibility Principle say?", "Design",
        ["A class should have one reason to change",
         "A class should have one method",
         "A program should have one class",
         "A function should have one line"], 0),
    MCQQuestion(
        "Q4", "Which Git command records staged changes?", "Git",
        ["git add", "git push", "git status", "git commit"], 3,
        difficulty="easy"),
    MCQQuestion(
        "Q5", "What is refactoring?", "Code Quality",
        ["Adding new features",
         "Rewriting a program from scratch",
         "Improving code structure without changing behaviour",
         "Fixing syntax errors"], 2),
    TrueFalseQuestion(
        "Q6", "An abstract class with abstract methods can be instantiated.",
        "Design", False,
        explanation="Python raises a TypeError until every abstract "
                    "method is implemented."),
    TrueFalseQuestion(
        "Q7", "A Python tuple can be changed after it is created.",
        "Python", False, difficulty="easy",
        explanation="Tuples are immutable; use a list instead."),
    ShortAnswerQuestion(
        "Q8", "Which Python keyword raises an exception?", "Python",
        ["raise"]),
    ShortAnswerQuestion(
        "Q9", "What is the term for repeated code that should be removed?",
        "Code Quality", ["duplicate code", "duplicated code", "duplication"],
        explanation="It breaks the DRY principle: Don't Repeat Yourself."),
]
