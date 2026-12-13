from app.user import Agent, Customer
from app.ticket import Ticket, TicketStatus, Department, Enum
import app.ticket_service as ts

if __name__ == "__main__":
    agent = Agent("a111", "agent_max", "agentmax@gmail.com", Department.NETWORKING)
    customer1 = Customer("c111", "angry_customer", "angrycust@gmail.com", "22 5th street, california USA")
    customer2 = Customer("c222", "angry_customer", "angrycust@gmail.com", "22 5th street, california USA")
    customer3 = Customer("c333", "angry_customer", "angrycust@gmail.com", "22 5th street, california USA")

    tkt1 = customer1.create_ticket()
    tkt2 = customer1.create_ticket()
    tkt3 = customer2.create_ticket()
    tkt4 = customer3.create_ticket()

    agent.show_active_tickets()

    agent.assign_ticket(tkt1)
    agent.assign_ticket(tkt2)
    agent.assign_ticket(tkt3)

    # ts.show_ticket_info(tkt1)

    agent.show_tickets_history()
    agent.show_active_tickets()

    agent.resolve_ticket(tkt1)

    customer1.show_active_tickets()
    customer1.show_tickets_history()

    customer1.delete_ticket(tkt1)

