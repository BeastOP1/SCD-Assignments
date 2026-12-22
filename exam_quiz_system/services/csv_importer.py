

import csv
import string
from pathlib import Path
from typing import Any, Dict, List, Tuple

from exceptions.custom_exceptions import InvalidQuestionError, StorageError

REQUIRED_COLUMNS = ("type", "text", "topic", "answer")
LIST_SEPARATOR = "|"


def read_questions(path: str) -> Tuple[List[Tuple[int, Dict[str, Any]]],
                                       List[str]]:
    """Convert each row of a CSV file to question fields.

    Returns:
        Pairs of line number and fields, and a message for each bad row.

    Raises:
        StorageError: If the file or its header cannot be read.
    """
    records = []
    problems = []
    try:
        # utf-8-sig also handles the marker Excel adds to UTF-8 files.
        with Path(path).open(encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file, skipinitialspace=True)
            _check_header(reader)
            for row in reader:
                try:
                    records.append((reader.line_num, _parse_row(row)))
                except InvalidQuestionError as error:
                    problems.append(f"Line {reader.line_num}: {error}")
    except UnicodeDecodeError as error:
        raise StorageError(
            'Cannot read the file. Save it as "CSV UTF-8" and try again.'
        ) from error
    except (OSError, ValueError, csv.Error) as error:
        raise StorageError(f"Cannot read {path}: {error}") from error
    return records, problems


def _check_header(reader: csv.DictReader) -> None:
    """Tidy the column names and check that none are missing."""
    names = [name.strip().lower() for name in reader.fieldnames or []]
    missing = [name for name in REQUIRED_COLUMNS if name not in names]
    if missing:
        raise StorageError(f"Missing CSV columns: {', '.join(missing)}.")
    reader.fieldnames = names


def _parse_row(row: Dict[str, Any]) -> Dict[str, Any]:
    """Return the fields expected by the question factory."""
    if None in row:
        raise InvalidQuestionError(
            "Too many columns. Put quotes around text that has commas.")
    cells = {name: (value or "").strip() for name, value in row.items()}
    type_name = cells["type"].lower()
    fields = {
        "type": type_name,
        "text": cells["text"],
        "topic": cells["topic"],
        "subject": cells.get("subject") or "General",
        "difficulty": (cells.get("difficulty") or "medium").lower(),
        "explanation": cells.get("explanation", ""),
        "tags": _split(cells.get("tags", "")),
    }
    parse_answer = _ANSWER_PARSERS.get(type_name)
    if parse_answer:  # The factory reports unknown types.
        fields.update(parse_answer(cells))
    return fields


def _split(text: str) -> List[str]:
    return [part.strip() for part in text.split(LIST_SEPARATOR)
            if part.strip()]


def _parse_mcq(cells: Dict[str, str]) -> Dict[str, Any]:
    letter = cells["answer"].upper()
    if len(letter) != 1 or letter not in string.ascii_uppercase:
        raise InvalidQuestionError(
            "The answer of an MCQ must be an option letter, such as B.")
    return {"options": _split(cells.get("options", "")),
            "correct_index": string.ascii_uppercase.index(letter)}


def _parse_true_false(cells: Dict[str, str]) -> Dict[str, Any]:
    answer = cells["answer"].lower()
    if answer not in ("true", "false"):
        raise InvalidQuestionError("The answer must be True or False.")
    return {"is_true": answer == "true"}


def _parse_short_answer(cells: Dict[str, str]) -> Dict[str, Any]:
    return {"accepted_answers": _split(cells["answer"])}


_ANSWER_PARSERS = {
    "mcq": _parse_mcq,
    "true_false": _parse_true_false,
    "short_answer": _parse_short_answer,
}
