from abc import ABC, abstractmethod
from app import ticket_service as ts
from app.ticket import Ticket, Department


class User(ABC):
    def __init__(self, user_id, username, email):
        self._user_id = user_id
        self._username = username
        self._email = email

    @abstractmethod
    def display_info(self) -> None:
        ...


class Customer(User):
    def __init__(self, customer_id, username, email, address):
        super().__init__(user_id=customer_id, username=username, email=email)
        self._address = address

    def display_info(self) -> None:
        print(f"Customer information:\n"
              f"Customer ID: {super()._user_id}\n"
              f"Username: {super()._username}\n"
              f"Email: {super()._email}\n"
              f"Address: {self._address}\n")

    # region customer property
    @property
    def customer_id(self): return self._user_id
    # TODO: Fix the property for customer and agent and debug the rest of the errors.
    @property
    def username(self): return super()._username

    @property
    def email(self): return super()._email

    @property
    def address(self): return self._address
    # endregion

    def create_ticket(self):
        ts.create_ticket(self.customer_id)

    def show_tickets_history(self):
        ts.show_tickets_history(self.customer_id)

    def show_active_tickets(self):
        ts.show_active_tickets(self.customer_id)

    def delete_ticket(self, ticket_obj: Ticket):
        ts.delete_ticket(ticket_obj, self.customer_id)


class Agent(User):
    def __init__(self, agent_id, username, email, dept: Department):
        super().__init__(user_id=agent_id, username=username, email=email)
        self._dept = dept

    def display_info(self) -> None:
        print(f"Agent information:\n"
              f"Agent ID: {super()._user_id}\n"
              f"Username: {super()._username}\n"
              f"Email: {super()._email}\n"
              f"Department: {self._dept}\n")

    # region Agent property
    @property
    def agent_id(self): return super()._user_id

    @property
    def username(self): return super()._username

    @property
    def email(self): return super()._email

    @property
    def dept(self): return self._dept
    # endregion

    def assign_ticket(self, ticker_obj: Ticket):
        ts.assign_ticket(ticker_obj, self.agent_id, self._dept)

    def show_tickets_history(self):
        ts.show_tickets_history(self.agent_id)

    def show_active_tickets(self):
        ts.show_active_tickets(self.agent_id)

    def resolve_ticket(self, ticket_obj: Ticket):
        ts.resolve_ticket(ticket_obj, self.agent_id)



