from app.ticket import Ticket, TicketStatus, Department
from app.notifier import send_notification
from app.notification import EmailNotifier, ConsoleNotifier

list_of_tickets: list[Ticket] = []  # in-memory storage


# region helper function
def agent_display(agent_id: str) -> str:
    if agent_id == -1:
        return "Not Assigned"
    return agent_id


def find_ticket_index(ticket_obj: Ticket) -> int:  # helper function
    index = 0
    for tkt_obj in list_of_tickets:
        if ticket_obj.ticket_id == tkt_obj.ticket_id:
            return index
        index += 1
    return index


def show_ticket_info(tkt_obj):  # system function
    print(f"Ticket Information:\n"
          f"ID: {tkt_obj.ticket_id}\n"
          f"creation date: {tkt_obj.creation_date}\n"
          f"status: {tkt_obj.status.value}\n"
          f"department: {tkt_obj.dept.value}\n"
          f"created by customer: {tkt_obj.customer_id}\n"
          f"assigned by agent: {agent_display(tkt_obj.agent_id)}\n")


# endregion


def create_ticket(customer_id) -> Ticket:  # customer function
    new_ticket = Ticket(customer_id)
    list_of_tickets.append(new_ticket)
    e_n = EmailNotifier("Ticket Created", f"A new ticket with ID: {new_ticket.ticket_id}"
                                          f" was created for customer ID: {customer_id}")
    c_n = ConsoleNotifier("Ticket Created", f"A new ticket with ID: {new_ticket.ticket_id} "
                                            f"was created for customer ID: {customer_id}")
    send_notification(e_n)
    send_notification(c_n)
    return new_ticket


def assign_ticket(ticket_obj: Ticket, agent_id, dept: Department):  # agent function
    if ticket_obj.agent_id != -1:
        raise Exception("This ticket is already assigned wth another agent!")
    tkt_index = find_ticket_index(ticket_obj)
    list_of_tickets[tkt_index].agent_id = agent_id
    list_of_tickets[tkt_index].status = TicketStatus.IN_PROGRESS
    list_of_tickets[tkt_index].dept = dept


def resolve_ticket(ticket_obj: Ticket, agent_id):  # agent function
    if ticket_obj.agent_id == -1:
        raise Exception("This ticket is not assigned to this agent yet!")
    if ticket_obj.status == TicketStatus.RESOLVED:
        raise Exception("This ticket already have been resolved")
    tkt_index = find_ticket_index(ticket_obj)
    list_of_tickets[tkt_index].status = TicketStatus.RESOLVED
    e_n = EmailNotifier("Ticket Closed", f"This ticket {ticket_obj.ticket_id} have been resolved by agent {agent_id}.")
    c_n = ConsoleNotifier("Ticket Closed",
                          f"This ticket {ticket_obj.ticket_id} have been resolved by agent {agent_id}.")
    send_notification(e_n)
    send_notification(c_n)


def delete_ticket(ticket_obj: Ticket, customer_id):  # customer function
    tkt_index = find_ticket_index(ticket_obj)
    e_n = EmailNotifier("Ticket Deleted",
                        f"This ticket {ticket_obj.ticket_id} have been deleted by customer {customer_id}.")
    c_n = ConsoleNotifier("Ticket Deleted",
                          f"This ticket {ticket_obj.ticket_id} have been deleted by customer {customer_id}.")
    send_notification(e_n)
    send_notification(c_n)
    list_of_tickets.pop(tkt_index)


def show_tickets_history(user_id):  # user function
    flag: bool = False
    print("=================   Tickets History   ===========================")
    for ticket_obj in list_of_tickets:
        if (ticket_obj.agent_id == user_id or ticket_obj.customer_id == user_id) and \
                ticket_obj.status is TicketStatus.RESOLVED:
            show_ticket_info(ticket_obj)
            flag = True
    if not flag:
        print("There's no history to show!")
    print("=================================================================\n")


def show_active_tickets(user_id):  # user function
    flag: bool = False
    print("=================   Active Tickets   ===========================")
    for ticket_obj in list_of_tickets:
        if (ticket_obj.agent_id == user_id or ticket_obj.customer_id == user_id) and \
                (ticket_obj.status is TicketStatus.OPEN or ticket_obj.status is TicketStatus.IN_PROGRESS):
            show_ticket_info(ticket_obj)
            flag = True
    if not flag:
        print("There's no active tickets to show!")
    print("=================================================================\n")


def show_all_time_tickets():  # system function
    for ticket_obj in list_of_tickets:
        show_ticket_info(ticket_obj)
