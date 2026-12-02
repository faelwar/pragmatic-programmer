from abc import ABC, abstractmethod
import smtplib


class AbstractNotifier(ABC):
    def __init__(self, host="smtp.internal", port=25, retries=3, timeout=10):
        self.host = host
        self.port = port
        self.retries = retries
        self.timeout = timeout

    @abstractmethod
    def send(self, to, subject, body):
        ...

    @abstractmethod
    def send_bulk(self, recipients, subject, body):
        ...

    def _connect(self):
        return smtplib.SMTP(self.host, self.port, timeout=self.timeout)


class EmailNotifier(AbstractNotifier):
    def send(self, to, subject, body):
        conn = self._connect()
        conn.sendmail("noreply@example.com", [to], f"Subject: {subject}\n\n{body}")

    def send_bulk(self, recipients, subject, body):
        for r in recipients:
            self.send(r, subject, body)


class SmsNotifier(EmailNotifier):
    """Reuses EmailNotifier plumbing; SMS goes through the email-to-SMS gateway."""

    def send(self, to, subject, body):
        super().send(f"{to}@sms-gateway.example.com", "", body[:160])

    def send_bulk(self, recipients, subject, body):
        raise NotImplementedError("bulk SMS not supported")


class NotifierFactory:
    _registry = {"email": EmailNotifier, "sms": SmsNotifier}

    @classmethod
    def create(cls, kind, **kwargs):
        return cls._registry[kind](**kwargs)


class NotifierFactoryProvider:
    @staticmethod
    def get_factory():
        return NotifierFactory


def notify_overdue(user):
    factory = NotifierFactoryProvider.get_factory()
    notifier = factory.create("email")
    notifier.send(user.email, "Overdue invoice", "Please pay your invoice.")
