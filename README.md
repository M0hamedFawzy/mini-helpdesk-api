# 🎫 Mini Helpdesk Ticket Management System

A small, beginner-friendly **Python OOP project** that simulates a helpdesk ticket management system.

Customers can create and manage support tickets, agents can take ownership of tickets and resolve them, and an admin can view all tickets currently in the system.

This project started as a practical way to practise object-oriented programming, Python modules, and the relationship between different parts of an application. It runs in the terminal and stores data in memory, so **you do not need to install or configure a database**.

---

## 📚 Table of contents

- [What can it do?](#-what-can-it-do)
- [How the helpdesk works](#-how-the-helpdesk-works)
- [The notification system](#-the-notification-system)
- [OOP and Python concepts practised](#-oop-and-python-concepts-practised)
- [Project structure](#-project-structure)
- [Requirements](#-requirements)
- [Getting started](#-getting-started)
- [Running the simulation](#-running-the-simulation)
- [Running the tests](#-running-the-tests)
- [Current limitations](#-current-limitations)
- [Possible next steps](#-possible-next-steps)

---

## ✨ What can it do?

The application has three roles, each with its own set of actions.

### 👤 Customer

A customer can:

- Create a new support ticket.
- View resolved tickets (ticket history).
- View open and in-progress tickets (active tickets).
- Delete one of their tickets through the CLI simulation.
- Display their profile information.

### 🧑‍💻 Agent

An agent belongs to a department and can:

- View tickets that have not been assigned yet.
- Assign an available ticket to themselves.
- View resolved tickets (ticket history).
- View their active tickets.
- Resolve one of their assigned tickets through the CLI simulation.
- Display their profile information.

### 🛠️ Admin

The admin can view all tickets currently stored in the application, regardless of the customer or assigned agent.

---

## 🔄 How the helpdesk works

A ticket follows a simple workflow:

```text
Customer creates a ticket
          |
          v
      OPEN ticket
          |
          | An agent assigns it
          v
  IN_PROGRESS ticket
          |
          | The agent resolves it
          v
    RESOLVED ticket
```

The application currently uses these ticket statuses:

| Status | Meaning |
|---|---|
| `OPEN` | The ticket has been created and is waiting for an agent. |
| `IN_PROGRESS` | An agent has taken the ticket and is working on it. |
| `RESOLVED` | The ticket has been resolved. It appears in ticket history. |

The ticket service is responsible for creating, assigning, resolving, deleting, and displaying tickets. It currently keeps all tickets in an in-memory list named `list_of_tickets`.

---

## 🔔 The notification system

The project includes a small notification system to practise **abstraction, inheritance, interfaces, and Python's `Protocol`**.

Notifications are created when a ticket is:

- Created by a customer.
- Resolved by an agent.
- Deleted by a customer.

For each of these actions, the ticket service creates an `EmailNotifier` and a `ConsoleNotifier`, then passes them to the `send_notification()` function.

### 1. The `Notification` base class

In `notification.py`, the `Notification` class stores information shared by notification types:

- Creation date and time.
- Action type (for example, `Ticket Created`).
- Message body.

Both `EmailNotifier` and `ConsoleNotifier` inherit from this class. Each class implements its own `send()` method.

### 2. The `Notifier` Protocol

In `notifier.py`, the project defines this protocol:

```python
from typing import Protocol


class Notifier(Protocol):
    def send(self) -> None:
        ...
```

A **Protocol** describes the methods an object is expected to provide. Here, the requirement is simple: a notifier must have a `send()` method that takes no additional arguments and returns `None`.

The `send_notification()` function uses that protocol as a type hint:

```python
def send_notification(notifier: Notifier):
    notifier.send()
```

This is an example of **structural subtyping**, sometimes explained as *duck typing*: an object can be used as a `Notifier` because it provides the required `send()` method. It does not have to inherit from the `Notifier` protocol explicitly.

Both `EmailNotifier` and `ConsoleNotifier` satisfy this requirement because they implement `send()`.

### 3. How the pieces work together

```text
                 ticket_service.py
                         |
           Creates a notification object
                         |
             +-----------+-----------+
             |                       |
             v                       v
       EmailNotifier            ConsoleNotifier
             |                       |
             +-----------+-----------+
                         |
                         v
                 send_notification()
                         |
                         v
                  Notifier Protocol
                  requires send()
                         |
                         v
                  notifier.send()
```

The protocol describes the expected interface, while each notifier class provides the actual implementation of `send()`.

> **Note:** `EmailNotifier` currently simulates an email notification by printing a message to the console. It does not connect to an email server or send a real email. `ConsoleNotifier` also prints its notification to the terminal.

---

## 🧠 OOP and Python concepts practised

The project brings several core OOP and Python concepts together:

- **Classes and objects:** `User`, `Customer`, `Agent`, `Ticket`, and the notification classes represent the main objects in the application.
- **Inheritance:** `Customer` and `Agent` inherit shared user information and behaviour from `User`. The two notifier classes inherit shared notification data from `Notification`.
- **Abstraction:** `User` is an abstract base class and requires subclasses to implement `display_info()`.
- **Encapsulation:** Attributes such as `_username` and `_email` are kept as internal attributes and exposed through properties.
- **Polymorphism:** Different notifier objects respond to the same `send()` method in their own way.
- **Enums:** Ticket statuses and departments use named values rather than relying on arbitrary strings.
- **Protocols and structural subtyping:** `Notifier` describes the `send()` interface without requiring notifier classes to inherit from it.
- **Composition and delegation:** User actions delegate ticket operations to `ticket_service`, while the ticket service delegates notification delivery to notifier objects.
- **Separation of responsibilities:** User classes, ticket logic, and notification logic are organised into separate modules.
- **Type hints:** Function parameters and return values use annotations such as `Ticket`, `Department`, `Protocol`, and built-in collection types.

---

## 📁 Project structure

```text
mini_helpdesk_api/
│
├── app/
│   ├── models/                 # Folder reserved for model-related code
│   ├── notification.py         # Notification base class and notifier implementations
│   ├── notifier.py             # Notifier Protocol and notification dispatcher
│   ├── ticket.py               # Ticket model, status, and department
│   ├── ticket_service.py       # Ticket operations and in-memory storage
│   └── user.py                 # User, Customer, and Agent classes
│
├── .gitignore                  # Files and folders Git should ignore
├── main.py                     # Small direct/demo entry point
├── simulation.py               # Interactive command-line simulation
├── test.py                     # Unit tests
└── README.md                   # Project documentation
```

### A quick look at the responsibilities

| File | Responsibility |
|---|---|
| `user.py` | Defines the abstract `User` class and its `Customer` and `Agent` subclasses. It provides the user-facing methods for ticket operations. |
| `ticket.py` | Defines a ticket and the enums used for ticket status and department. |
| `ticket_service.py` | Implements ticket operations and keeps the in-memory ticket list. It also creates notifications when relevant actions happen. |
| `notification.py` | Defines the shared `Notification` base class, `EmailNotifier`, and `ConsoleNotifier`. |
| `notifier.py` | Defines the `Notifier` Protocol and the `send_notification()` dispatcher. |
| `main.py` | Provides a small direct example of creating users and tickets. |
| `simulation.py` | Provides the interactive terminal menus for customers, agents, and the admin. |
| `test.py` | Tests the main ticket operations and expected behaviour using `unittest`. |
| `.gitignore` | Prevents local and generated files, such as `.venv/` and `__pycache__/`, from being added to Git. |

---

## ⚙️ Requirements

- **Python 3.10 or newer**.
- A terminal, such as PowerShell, Command Prompt, or the PyCharm terminal.
- Git is recommended if you want to clone the repository and work with branches.

The project uses Python's standard library for the functionality shown here. No third-party packages, database server, or external notification service are required.

---

## 🚀 Getting started

### 1. Get the project

Clone the repository (replace the URL with the address of your GitHub repository):

```bash
git clone https://github.com/<your-username>/mini-helpdesk-api.git
cd mini-helpdesk-api
```

You can also download the project and open its folder directly in PyCharm.

### 2. Create a virtual environment

A virtual environment keeps this project's Python setup separate from other projects on your computer.

**Windows — PowerShell or PyCharm terminal:**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If you use Command Prompt instead of PowerShell, activate it with:

```bat
.venv\Scripts\activate.bat
```

**macOS or Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

There are currently no external packages to install. The virtual environment is optional for this standard-library-only project, but using one is a good habit when working on Python projects.

### 3. Run the application

Start the interactive simulation from the project root:

```bash
python simulation.py
```

---

## 💻 Running the simulation

When you start `simulation.py`, the main menu gives you four choices:

```text
============================================
          MINI HELPDESK SIMULATION
============================================

=============== MAIN MENU ===============
1. Progress as customer
2. Progress as agent
3. Progress as admin
0. Exit
```

Choose a role to continue:

1. **Customer:** Enter a customer ID. The simulation creates a profile the first time it sees that ID, or reuses the profile during the current session. You can then create, view, or delete tickets and display your profile information.
2. **Agent:** Enter an agent ID. The simulation creates a profile the first time it sees that ID, or reuses the profile during the current session. When creating a profile, you also choose the agent's department. You can then assign available tickets, view tickets, resolve assigned tickets, and display your profile information.
3. **Admin:** View all tickets currently in the system.
4. **Exit:** End the simulation.

The customer and agent profiles, along with all tickets, remain available while the simulation is running. They are not saved after you exit; see [Current limitations](#-current-limitations).

---

## 🧪 Running the tests

The project includes unit tests written with Python's built-in `unittest` framework. From the project root, run:

```bash
python -m unittest -v test
```

Or use test discovery:

```bash
python -m unittest discover -v
```

Each test starts with an empty ticket list. The tests also mock the notification dispatcher so that notification output and side effects do not interfere with the tests.

The current tests cover scenarios such as:

- A customer can create a ticket.
- An agent can assign an open ticket.
- A ticket that has already been assigned cannot be assigned again.
- An agent can resolve an assigned ticket.
- An unassigned ticket cannot be resolved.
- A customer can delete a ticket.
- Resolved tickets appear in ticket history, while open tickets appear in active tickets.
- A customer does not see another customer's tickets in their ticket list.

---

## ⚠️ Current limitations

This is a learning project and a command-line simulation, not a production-ready helpdesk system.

- **No permanent storage:** Tickets and profiles are stored in memory. All data is lost when the program exits.
- **No real authentication:** Choosing the customer or agent role in the CLI is only a simulation; it does not verify a user's identity.
- **Authorization needs strengthening:** The service layer should independently verify that a customer owns a ticket before deleting it and that an agent is assigned to a ticket before resolving it. Filtering tickets in the CLI is useful for the simulation, but it is not a security boundary.
- **No real email delivery:** `EmailNotifier` currently prints a simulated email notification. It is not integrated with an email provider or SMTP server.
- **No web interface or API:** Users interact with the application through the terminal.
- **In-memory ticket storage is global:** The ticket list is shared by the application while it is running, but it is not persisted between runs.

These limitations are expected for a practice project and provide useful areas to improve as you learn more.

---

## 🌱 Possible next steps

Here are a few ideas for extending the project:

- Add stronger validation and authorization checks inside `ticket_service.py`.
- Save users and tickets in a database such as SQLite or PostgreSQL.
- Add ticket priorities, such as low, medium, and high.
- Add comments or replies to tickets.
- Add timestamps for ticket assignment and resolution.
- Connect `EmailNotifier` to a real email service.
- Add more notifier types, such as file or SMS notifications, that provide the same `send()` method.
- Add more tests for invalid IDs, missing tickets, and permission checks.
- Turn the application into a REST API using Django REST Framework or FastAPI.

---

## 👋 A note

This project started as an OOP practice exercise and is intended to stay understandable and easy to experiment with. Feel free to explore the code, change the workflow, add new features, and write more tests as you learn.

**Thanks for checking out Mini Helpdesk!**
