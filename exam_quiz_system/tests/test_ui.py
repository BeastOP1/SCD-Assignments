"""Tests for terminal input and menu navigation."""
from exam_quiz_system import main
from exam_quiz_system.services.quiz_service import QuizService
from exam_quiz_system.ui import cli
from exam_quiz_system.ui.menu_handler import MenuHandler


def test_read_choice_asks_again(type_answers):
    type_answers("", "9", "10", " 1 ")
    assert cli.read_choice("? ", ["1", "0"]) == "1"


def test_read_number_asks_again(type_answers):
    type_answers("abc", "", "0", "6", "5")
    assert cli.read_number("? ", 1, 5) == 5


def test_read_answer_asks_again(type_answers, mcq):
    type_answers("Z", "", "a")
    assert cli.read_answer(mcq) == "a"


def test_take_quiz_shows_feedback_and_score(type_answers, capsys,
                                            short_answer):
    type_answers("1", "1", "Lahore", "0")
    MenuHandler(QuizService([short_answer])).run()
    output = capsys.readouterr().out
    assert "The correct answer is: Karachi / Karachi City" in output
    assert "Why: By population." in output
    assert "You scored 0/1 (0%)" in output


def test_correct_answer_is_scored(type_answers, capsys, mcq):
    type_answers("1", "1", "B", "0")
    MenuHandler(QuizService([mcq])).run()
    output = capsys.readouterr().out
    assert "Correct!" in output
    assert "You scored 1/1 (100%)" in output


def test_take_quiz_with_no_questions(type_answers, capsys):
    type_answers("1", "0")
    MenuHandler(QuizService([])).run()
    assert "There are no questions yet." in capsys.readouterr().out


def test_application_starts_and_exits(type_answers, capsys):
    type_answers("0")
    main.main()
    assert "Goodbye!" in capsys.readouterr().out
