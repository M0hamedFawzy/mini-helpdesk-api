from datetime import datetime
from abc import ABC


class Notification(ABC):
    def __init__(self, creation_date, action_type, message_body):
        self._creation_date = creation_date
        self._action_type = action_type
        self._message_body = message_body


class ConsoleNotifier(Notification):
    def __init__(self, action_type, message_body):
        creation_date = datetime.now().strftime("%Y-%m-%d %H:%M")
        super().__init__(creation_date, action_type, message_body)

    def send(self) -> None:
        print(f"=========================================\n"
              f"Date: {self._creation_date}\n"
              f"Action Type: {self._action_type}\n"
              f"Message: {self._message_body}\n"
              f"This Notification displayed in the console!\n"
              f"==========================================\n")


class EmailNotifier(Notification):
    def __init__(self, action_type, message_body):
        creation_date = datetime.now().strftime("%Y-%m-%d %H:%M")
        super().__init__(creation_date, action_type, message_body)

    def send(self) -> None:
        print(f"=========================================\n"
              f"Date: {self._creation_date}\n"
              f"Action Type: {self._action_type}\n"
              f"Message: {self._message_body}\n"
              f"This Notification displayed through Email!\n"
              f"=========================================\n")
