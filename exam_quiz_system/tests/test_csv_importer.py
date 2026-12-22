"""Tests for reading questions from CSV files."""

from pathlib import Path

import pytest

from exceptions.custom_exceptions import StorageError
from services import csv_importer

HEADER = "type,text,topic,options,answer\n"
SAMPLE = Path(__file__).parent.parent / "data" / "sample_import.csv"


@pytest.fixture
def read(tmp_path):
    """Return a function that imports the given CSV text."""
    def _read(text, encoding="utf-8"):
        path = tmp_path / "questions.csv"
        path.write_bytes(text.encode(encoding))
        return csv_importer.read_questions(str(path))
    return _read


def test_each_type_is_converted(read):
    records, problems = read(
        HEADER
        + "MCQ,Pick two,Numbers,one | two,b\n"
        + '"true_false","Yes, it is",Any,,TRUE\n'
        + "short_answer,City?,Places,,Karachi|Lahore\n")
    assert problems == []
    assert [line for line, _ in records] == [2, 3, 4]
    fields = [data for _, data in records]
    assert fields[0]["options"] == ["one", "two"]
    assert fields[0]["correct_index"] == 1
    assert fields[0]["subject"] == "General"
    assert fields[1]["text"] == "Yes, it is"
    assert fields[1]["is_true"] is True
    assert fields[2]["accepted_answers"] == ["Karachi", "Lahore"]


@pytest.mark.parametrize("row", [
    "mcq,Pick,Any,a|b,two",
    "mcq,Pick,Any,a|b,",
    "true_false,Fact,Any,,maybe",
    "true_false,Too, many, commas,,True",
])
def test_bad_rows_are_reported_and_good_rows_kept(read, row):
    records, problems = read(HEADER + row + "\ntrue_false,Ok,Any,,True\n")
    assert len(records) == 1
    assert len(problems) == 1
    assert problems[0].startswith("Line 2:")


def test_option_letter_outside_options_is_rejected(read, question_service):
    records, _ = read(HEADER + "mcq,Pick,Any,a|b,C\n"
                               "essay,Discuss,Any,,x\n")
    added, problems = question_service.add_many(records)
    assert added == 0
    assert len(problems) == 2


def test_excel_utf8_file(read):
    records, _ = read(HEADER + "true_false,Ok,Any,,True\n", "utf-8-sig")
    assert len(records) == 1


@pytest.mark.parametrize("text, encoding", [
    ("", "utf-8"),
    ("type,text\nmcq,x\n", "utf-8"),
    (HEADER + "true_false,Café,Any,,True\n", "cp1252"),
])
def test_unreadable_files_are_reported(read, text, encoding):
    with pytest.raises(StorageError):
        read(text, encoding)


def test_missing_file_is_reported(tmp_path):
    for path in (tmp_path / "missing.csv", tmp_path):
        with pytest.raises(StorageError):
            csv_importer.read_questions(str(path))


def test_sample_import_file_is_valid(question_service):
    records, problems = csv_importer.read_questions(str(SAMPLE))
    assert problems == []
    assert question_service.add_many(records) == (3, [])
