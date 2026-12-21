from abc import ABC, abstractmethod


class NotificationSender(ABC):
    """Abstract base class defining the contract for all notification senders."""

    @abstractmethod
    def send(self, message: str) -> None:
        """Send a notification message."""
        pass


class EmailSender(NotificationSender):
    """IS-A NotificationSender: sends notifications via Email."""

    def send(self, message: str) -> None:
        print(f"Sending email: {message}")


class SMSSender(NotificationSender):
    """IS-A NotificationSender: sends notifications via SMS."""

    def send(self, message: str) -> None:
        print(f"Sending SMS: {message}")


class WhatsAppSender(NotificationSender):
    """IS-A NotificationSender: extension added without touching NotificationService."""

    def send(self, message: str) -> None:
        print(f"Sending WhatsApp message: {message}")