from app.user import Agent, Customer
from app.ticket import Ticket, TicketStatus, Department, Enum
import app.ticket_service as ts


if __name__ == "__main__":
    agent = Agent("a111", "agent_max", "agentmax@gmail.com", Department.NETWORKING)
    customer = Customer("c111", "angry_customer", "angrycust@gmail.com", "22 5th street, california USA")

    agent.display_info()
    customer.display_info()

    # customer.create_ticket()
    # customer.create_ticket()
    # customer.create_ticket()

    # ts.show_all_time_tickets()
