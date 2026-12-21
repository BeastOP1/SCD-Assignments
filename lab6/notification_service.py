class NotificationService:
    """HAS-A / USES-A NotificationSender (Composition).

    Delegates message delivery to the injected sender without knowing
    which concrete channel is being used.
    """

    def __init__(self, sender):
        self.sender = sender

    def notify(self, message: str) -> None:
        # Polymorphic call: no if/elif checks needed
        self.sender.send(message)