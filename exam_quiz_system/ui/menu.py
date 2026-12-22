

from typing import Callable, List, Tuple

from exceptions.custom_exceptions import QuizSystemError
from ui import cli


def run_menu(title: str, actions: List[Tuple[str, Callable[[], None]]],
             exit_label: str = "Back") -> None:
    """Show the actions until the user chooses 0.

    Every application error is caught here and shown as a message, so
    individual actions do not need their own error handling.
    """
    valid_choices = [str(number) for number in range(len(actions) + 1)]
    while True:
        cli.show(f"\n=== {title} ===")
        for number, (label, _) in enumerate(actions, start=1):
            cli.show(f"{number}. {label}")
        cli.show(f"0. {exit_label}")
        choice = int(cli.read_choice("Choose an option: ", valid_choices))
        if choice == 0:
            return
        try:
            actions[choice - 1][1]()
        except QuizSystemError as error:
            cli.show(f"[ERROR] {error}")
