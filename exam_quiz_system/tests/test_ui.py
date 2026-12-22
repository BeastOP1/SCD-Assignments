"""Tests for terminal input and menu navigation."""

import shutil
from pathlib import Path

import pytest

import main
from ui import cli

DATA_DIR = Path(main.DATA_DIR)


@pytest.fixture
def run_app(tmp_path, type_answers, capsys):
    """Return a function that runs the app and returns its output."""
    def _run(*answers):
        type_answers(*answers)
        main.main(tmp_path)
        return capsys.readouterr().out
    return _run


def test_read_choice_asks_again(type_answers):
    type_answers("", "9", "10", " 1 ")
    assert cli.read_choice("? ", ["1", "0"]) == "1"


def test_read_number_asks_again(type_answers):
    type_answers("abc", "", "0", "6", "5")
    assert cli.read_number("? ", 1, 5) == 5


def test_read_answer_asks_again(type_answers, mcq):
    type_answers("Z", "", "a")
    assert cli.read_answer(mcq) == "a"


def test_read_text_asks_again(type_answers):
    type_answers("", "  ", " ok ")
    assert cli.read_text("? ") == "ok"


def test_add_each_type_then_take_quiz(run_app):
    output = run_app(
        "2",
        "2", "1", "Pick b", "Maths", "Letters", "1",
        "2", "a", "b", "B", "It is b.", "x, y",
        "2", "2", "Water is wet", "Science", "Water", "2", "y", "", "",
        "2", "3", "Big city?", "Geography", "Cities", "3",
        "Karachi | Lahore", "", "",
        "0",
        "1", "2", "1", "A",   # wrong answer in the Letters topic
        "1", "3", "1", "T",   # right answer in the Water topic
        "0")
    assert "Saved as Q3." in output
    assert "The correct answer is: B) b" in output
    assert "Why: It is b." in output
    assert "You scored 0/1 (0%)" in output
    assert "You scored 1/1 (100%)" in output


def test_import_edit_search_and_delete(run_app):
    output = run_app(
        "2",
        "3", f'"{DATA_DIR / "sample_import.csv"}"',
        "3", str(DATA_DIR / "sample_import.csv"),
        "4", "Q2", "New text", "", "", "HARD", "", "new", "y", "n",
        "1", "new text",
        "5", "Q1", "n",
        "5", "Q1", "y",
        "5", "Q1",
        "0", "0")
    assert "3 question(s) imported." in output
    assert "Skipped - Line 2: This question already exists." in output
    assert "Question updated." in output
    assert "Q2  [Software Construction > Testing] New text" in output
    assert output.count("Question deleted.") == 1
    assert "[ERROR] There is no question 'Q1'." in output


def test_topic_menu(run_app):
    output = run_app("3", "1", "2", "Python", "Loops", "2", "python", "loops",
                     "1", "3", "Python", "Loops", "0", "0")
    assert "There are no topics yet." in output
    assert "- Loops (0 questions)" in output
    assert "[ERROR] Python already has a topic called Loops." in output
    assert "Topic deleted." in output


def test_take_quiz_with_no_questions(run_app):
    assert "There are no questions yet." in run_app("1", "0")


def test_first_run_uses_sample_questions(run_app, tmp_path):
    shutil.copy(DATA_DIR / "sample_questions.json", tmp_path)
    output = run_app("2", "1", "", "0", "0")
    assert "9 question(s) found." in output


def test_corrupt_data_stops_the_app_with_a_message(run_app, tmp_path):
    (tmp_path / "questions.json").write_text("{broken")
    output = run_app()
    assert output.startswith("[ERROR] Cannot read")
