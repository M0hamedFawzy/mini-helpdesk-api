from typing import Protocol


class Notifier(Protocol):
    def send(self) -> None:
        ...


def send_notification(notifier: Notifier):
    notifier.send()
