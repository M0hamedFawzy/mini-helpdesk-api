from app.ticket import Ticket, TicketStatus, Department
from app.notifier import send_notification
from app.notification import EmailNotifier, ConsoleNotifier

list_of_tickets: list[Ticket]  # in-memory storage


def find_ticket(ticket_obj: Ticket) -> int:  # helper function
    index = 0
    for tkt_obj in list_of_tickets:
        if ticket_obj.ticket_id == tkt_obj.ticket_id:
            return index
        index += 1


def show_ticket_info(ticket_id):  # system function
    for tkt_obj in list_of_tickets:
        if tkt_obj.ticket_id == ticket_id:
            print(f"Ticket Information:\n"
                  f"ID: {tkt_obj.ticket_id}\n"
                  f"creation date: {tkt_obj.creation_date}\n"
                  f"status: {tkt_obj.status}\n"
                  f"department: {tkt_obj.dept}\n"
                  f"created by customer: {tkt_obj.customer_id}\n"
                  f"assigned by agent: {tkt_obj.agent_id}\n")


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
    tkt_index = find_ticket(ticket_obj)
    list_of_tickets[tkt_index].agent_id = agent_id
    list_of_tickets[tkt_index].status = TicketStatus.IN_PROGRESS
    list_of_tickets[tkt_index].dept = dept


def resolve_ticket(ticket_obj: Ticket, agent_id):  # agent function
    if ticket_obj.agent_id == -1:
        raise Exception("This ticket is not assigned to an agent yet!")
    if ticket_obj.status == TicketStatus.RESOLVED:
        raise Exception("This ticket already have been resolved")
    tkt_index = find_ticket(ticket_obj)
    list_of_tickets[tkt_index].status = TicketStatus.RESOLVED
    e_n = EmailNotifier("Ticket Closed", f"This ticket {ticket_obj.ticket_id} have been resolved by agent {agent_id}.")
    c_n = ConsoleNotifier("Ticket Closed", f"This ticket {ticket_obj.ticket_id} have been resolved by agent {agent_id}.")
    send_notification(e_n)
    send_notification(c_n)


def delete_ticket(ticket_obj: Ticket, customer_id):  # customer function
    tkt_index = find_ticket(ticket_obj)
    e_n = EmailNotifier("Ticket Deleted",
                        f"This ticket {ticket_obj.ticket_id} have been deleted by customer {customer_id}.")
    c_n = ConsoleNotifier("Ticket Deleted",
                          f"This ticket {ticket_obj.ticket_id} have been deleted by customer {customer_id}.")
    send_notification(e_n)
    send_notification(c_n)
    list_of_tickets.pop(tkt_index)


def show_tickets_history(user_id):  # user function
    for ticket_obj in list_of_tickets:
        if (ticket_obj.agent_id == user_id or ticket_obj.customer_id == user_id) and \
                ticket_obj.status is TicketStatus.RESOLVED:
            print(f"Ticket Information:\n"
                  f"ID: {ticket_obj.ticket_id}\n"
                  f"creation date: {ticket_obj.creation_date}\n"
                  f"status: {ticket_obj.status}\n"
                  f"department: {ticket_obj.dept}\n"
                  f"created by customer: {ticket_obj.customer_id}\n"
                  f"assigned by agent: {ticket_obj.agent_id}\n"
                  f"------------------------------------------------\n")


def show_active_tickets(user_id):  # user function
    for ticket_obj in list_of_tickets:
        if (ticket_obj.agent_id == user_id or ticket_obj.customer_id == user_id) and \
                (ticket_obj.status is TicketStatus.OPEN or ticket_obj.status is TicketStatus.IN_PROGRESS):
            agent_display = ("Not Assigned yet" if ticket_obj.agent_id == -1 else ticket_obj.agent_id)
            print(f"Ticket Information:\n"
                  f"ID: {ticket_obj.ticket_id}\n"
                  f"creation date: {ticket_obj.creation_date}\n"
                  f"status: {ticket_obj.status}\n"
                  f"department: {ticket_obj.dept}\n"
                  f"created by customer: {ticket_obj.customer_id}\n"
                  f"assigned by agent: {agent_display}\n"
                  f"------------------------------------------------\n")


def show_all_time_tickets():  # system function
    for tkt_obj in list_of_tickets:
        print(f"Ticket Information:\n"
              f"ID: {tkt_obj.ticket_id}\n"
              f"creation date: {tkt_obj.creation_date}\n"
              f"status: {tkt_obj.status}\n"
              f"department: {tkt_obj.dept}\n"
              f"created by customer: {tkt_obj.customer_id}\n"
              f"assigned by agent: {tkt_obj.agent_id}\n")
