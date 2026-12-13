"""Interactive command-line simulation for the mini helpdesk application.

Run from the project root with:
    python simulation.py

Customers, agents, and tickets are kept in memory for this program run only.
"""

from app.user import Agent, Customer
from app.ticket import Department, TicketStatus
import app.ticket_service as ts


# These registries let a user return to the same customer/agent during the run.
customers: dict[str, Customer] = {}
agents: dict[str, Agent] = {}


def read_choice(prompt: str, valid_choices: set[str]) -> str:
    """Read a menu choice and keep prompting until it is valid."""
    while True:
        choice = input(prompt).strip()
        if choice in valid_choices:
            return choice
        print(f"Invalid choice. Please choose one of: {', '.join(sorted(valid_choices))}.")


def get_customer() -> Customer | None:
    """Find a customer in this session or register a new one."""
    customer_id = input("Customer ID (or press Enter to go back): ").strip()
    if not customer_id:
        return None

    if customer_id in customers:
        return customers[customer_id]

    print("No customer with this ID exists in this session. Let's create a profile.")
    username = input("Username: ").strip()
    email = input("Email: ").strip()
    address = input("Address: ").strip()

    customer = Customer(customer_id, username, email, address)
    customers[customer_id] = customer
    print(f"Customer '{username}' registered successfully.\n")
    return customer


def get_agent() -> Agent | None:
    """Find an agent in this session or register a new one."""
    agent_id = input("Agent ID (or press Enter to go back): ").strip()
    if not agent_id:
        return None

    if agent_id in agents:
        return agents[agent_id]

    print("No agent with this ID exists in this session. Let's create a profile.")
    username = input("Username: ").strip()
    email = input("Email: ").strip()

    departments = list(Department)
    if not departments:
        print("No departments are configured in app.ticket.Department.")
        return None

    print("Choose the agent's department:")
    for index, department in enumerate(departments, start=1):
        print(f"{index}. {department.name}")

    while True:
        raw_choice = input("Department number: ").strip()
        try:
            department_index = int(raw_choice) - 1
            if 0 <= department_index < len(departments):
                department = departments[department_index]
                break
        except ValueError:
            pass
        print(f"Please enter a number between 1 and {len(departments)}.")

    agent = Agent(agent_id, username, email, department)
    agents[agent_id] = agent
    print(f"Agent '{username}' registered successfully.\n")
    return agent


def display_ticket_choices(tickets: list, title: str) -> None:
    """Display a compact list of tickets for selection."""
    print(f"\n--- {title} ---")
    for ticket in tickets:
        print(
            f"ID: {ticket.ticket_id} | "
            f"Status: {ticket.status.value} | "
            f"Department: {ticket.dept.value} | "
            f"Customer: {ticket.customer_id} | "
            f"Agent: {ticket.agent_id}"
        )
    print()


def select_ticket(tickets: list, title: str):
    """Let the user select a ticket by its ID."""
    if not tickets:
        print("There are no matching tickets.\n")
        return None

    display_ticket_choices(tickets, title)
    requested_id = input("Enter the ticket ID (or press Enter to cancel): ").strip()
    if not requested_id:
        return None

    for ticket in tickets:
        if str(ticket.ticket_id) == requested_id:
            return ticket

    print("No matching ticket was found.\n")
    return None


def customer_menu(customer: Customer) -> None:
    while True:
        print(f"\n========== CUSTOMER: {customer.username} ==========")
        print("1. Create a ticket")
        print("2. Show tickets history")
        print("3. Show active tickets")
        print("4. Delete a ticket")
        print("5. Display customer information")
        print("0. Back to main menu")

        choice = read_choice("Choose an action: ", {"1", "2", "3", "4", "5", "0"})

        try:
            if choice == "1":
                ticket = customer.create_ticket()
                print(f"Ticket created successfully. Ticket ID: {ticket.ticket_id}\n")
            elif choice == "2":
                customer.show_tickets_history()
            elif choice == "3":
                customer.show_active_tickets()
            elif choice == "4":
                customer_tickets = [
                    ticket for ticket in ts.list_of_tickets
                    if ticket.customer_id == customer.customer_id
                ]
                ticket = select_ticket(customer_tickets, "Your tickets")
                if ticket is not None:
                    customer.delete_ticket(ticket)
                    print("Ticket deleted successfully.\n")
            elif choice == "5":
                customer.display_info()
            else:
                return
        except Exception as error:
            print(f"The action could not be completed: {error}\n")


def agent_menu(agent: Agent) -> None:
    while True:
        print(f"\n========== AGENT: {agent.username} ==========")
        print("1. Assign an open, unassigned ticket")
        print("2. Show tickets history")
        print("3. Show active tickets")
        print("4. Resolve an assigned ticket")
        print("5. Display agent information")
        print("0. Back to main menu")

        choice = read_choice("Choose an action: ", {"1", "2", "3", "4", "5", "0"})

        try:
            if choice == "1":
                available_tickets = [
                    ticket for ticket in ts.list_of_tickets
                    if ticket.agent_id == -1 and ticket.status == TicketStatus.OPEN
                ]
                ticket = select_ticket(available_tickets, "Available tickets")
                if ticket is not None:
                    agent.assign_ticket(ticket)
                    print(f"Ticket {ticket.ticket_id} assigned to {agent.username}.\n")
            elif choice == "2":
                agent.show_tickets_history()
            elif choice == "3":
                agent.show_active_tickets()
            elif choice == "4":
                assigned_tickets = [
                    ticket for ticket in ts.list_of_tickets
                    if ticket.agent_id == agent.agent_id
                    and ticket.status != TicketStatus.RESOLVED
                ]
                ticket = select_ticket(assigned_tickets, "Your assigned tickets")
                if ticket is not None:
                    agent.resolve_ticket(ticket)
                    print(f"Ticket {ticket.ticket_id} resolved successfully.\n")
            elif choice == "5":
                agent.display_info()
            else:
                return
        except Exception as error:
            print(f"The action could not be completed: {error}\n")


def admin_view() -> None:
    """Call the system-level ticket_service function directly."""
    print("\n========== ADMIN: ALL-TIME TICKETS ==========")
    if not ts.list_of_tickets:
        print("There are currently no tickets.\n")
    else:
        ts.show_all_time_tickets()
    input("Press Enter to return to the main menu...")


def main() -> None:
    print("============================================")
    print("          MINI HELPDESK SIMULATION          ")
    print("============================================")

    while True:
        print("\n=============== MAIN MENU ===============")
        print("1. Progress as customer")
        print("2. Progress as agent")
        print("3. Progress as admin")
        print("0. Exit")

        choice = read_choice("Choose a role: ", {"1", "2", "3", "0"})

        if choice == "1":
            customer = get_customer()
            if customer is not None:
                customer_menu(customer)
        elif choice == "2":
            agent = get_agent()
            if agent is not None:
                agent_menu(agent)
        elif choice == "3":
            admin_view()
        else:
            print("Thank you for using Mini Helpdesk. Goodbye!")
            break


if __name__ == "__main__":
    main()
