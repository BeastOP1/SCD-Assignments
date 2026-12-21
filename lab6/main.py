from senders import EmailSender, SMSSender, WhatsAppSender
from notification_service import NotificationService


def main():
    message = "Your order is ready!"

    # Same service, interchangeable senders (Polymorphism + Composition)
    senders = [
        EmailSender(),
        SMSSender(),
        WhatsAppSender(),  # Extended without changing NotificationService
    ]

    for sender in senders:
        service = NotificationService(sender)
        service.notify(message)


if __name__ == "__main__":
    main()