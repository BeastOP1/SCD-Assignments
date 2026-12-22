

class Topic:
    """Groups related questions, for example "Loops"."""

    def __init__(self, name: str):
        self._name = name

    @property
    def name(self) -> str:
        """Name shown to the user."""
        return self._name
