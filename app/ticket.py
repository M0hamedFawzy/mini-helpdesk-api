from enum import Enum
import datetime


class TicketStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in-progress"
    RESOLVED = "closed"


class Department(str, Enum):
    TECHNICAL = "technical"
    SERVER = "server"
    NETWORKING = "networking"
    NOT_ASSIGNED = "not assigned"


class Ticket:
    counter: int

    def __init__(self, customer_id):
        self._ticket_id = Ticket.counter
        self._creation_date = datetime.date
        self._customer_id = customer_id
        self._agent_id = -1  # setter & getter property
        self._status = TicketStatus.OPEN  # setter & getter property
        self._dept = Department.NOT_ASSIGNED
        Ticket.counter += 1

    # Encapsulation
    @property
    def ticket_id(self):
        return self._ticket_id

    @property
    def agent_id(self):
        return self._agent_id

    @agent_id.setter
    def agent_id(self, agt_id):
        self._agent_id = agt_id

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, stat):
        self._status = stat

    @property
    def creation_date(self):
        return self._creation_date

    @property
    def dept(self):
        return self._dept

    @property
    def agent_id(self):
        return self._agent_id

    @property
    def customer_id(self):
        return self._customer_id

    @dept.setter
    def dept(self, value):
        self._dept = value


