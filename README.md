# Mini Helpdesk Ticket Management System

A small, beginner-friendly **Python OOP project** that simulates a helpdesk. Customers can create and manage support tickets, agents can take ownership of tickets and resolve them, and an admin can view all tickets.

This project was built as a practical way to practise object-oriented programming concepts and organising Python code into modules. It runs in the terminal and currently stores its data in memory, so it does not need a database.

---

## Table of contents

- [What can it do?](#what-can-it-do)
- [How the helpdesk works](#how-the-helpdesk-works)
- [OOP concepts practised](#oop-concepts-practised)
- [Project structure](#project-structure)
- [Requirements](#requirements)
- [Getting started](#getting-started)
- [Running the simulation](#running-the-simulation)
- [Running the tests](#running-the-tests)
- [Current limitations](#current-limitations)
- [Possible next steps](#possible-next-steps)

---

## What can it do?

The application has three roles, each with a different set of actions.

### 👤 Customer

A customer can:

- Create a new support ticket.
- View their resolved tickets (ticket history).
- View their open and in-progress tickets (active tickets).
- Delete one of their tickets through the CLI.
- Display their profile information.

### 🧑‍💻 Agent

An agent belongs to a department and can:

- View available tickets that have not been assigned yet.
- Assign an available ticket to themselves.
- View their resolved tickets (ticket history).
- View their active tickets.
- Resolve one of their assigned tickets through the CLI.
- Display their profile information.

### 🛠️ Admin

The admin can view all tickets currently stored in the application, regardless of their customer or assigned agent.

---

## How the helpdesk works

A ticket moves through a simple workflow:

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

When a ticket is created, resolved, or deleted, the ticket service invokes the notification system. The project includes email and console notifier classes.

---

## OOP concepts practised

The project is designed to put core OOP ideas into practice:

- **Classes and objects:** `User`, `Customer`, `Agent`, and `Ticket` represent the main objects in the application.
- **Inheritance:** `Customer` and `Agent` inherit shared user information and behaviour from `User`.
- **Abstraction:** `User` is an abstract base class and requires subclasses to implement `display_info()`.
- **Encapsulation:** Attributes such as `_username` and `_email` are kept as internal attributes and exposed through properties.
- **Enums:** Ticket statuses and departments use named values rather than relying on arbitrary strings.
- **Composition and delegation:** User actions call the ticket service, while notification classes handle notification behaviour.
- **Separation of responsibilities:** User classes, ticket logic, and notification logic are placed in separate modules.

---

## Project structure

```text
mini_helpdesk_api/
│
├── app/
│   ├── models/                 # Additional model-related files, if used
│   ├── notification.py         # Email and console notifier classes
│   ├── notifier.py             # Notification dispatching
│   ├── ticket.py               # Ticket model, status, and department
│   ├── ticket_service.py       # Ticket operations and in-memory storage
│   └── user.py                 # User, Customer, and Agent classes
│
├── main.py                     # Small direct/demo entry point
├── simulation.py               # Interactive command-line simulation
├── test.py                     # Unit tests
└── README.md
```

### A quick look at the responsibilities

| File | Responsibility |
|---|---|
| `user.py` | Defines the abstract `User` class and its `Customer` and `Agent` subclasses. |
| `ticket.py` | Defines a ticket and the enums used for ticket status and department. |
| `ticket_service.py` | Creates, assigns, resolves, deletes, and displays tickets. It also keeps the in-memory ticket list. |
| `notification.py` | Contains the notification classes. |
| `notifier.py` | Provides the function used to dispatch notifications. |
| `simulation.py` | Provides the interactive terminal menus for customers, agents, and the admin. |
| `test.py` | Checks the main ticket operations and expected behaviour. |

---

## Requirements

- **Python 3.10 or newer**
- A terminal (PowerShell, Command Prompt, or the PyCharm terminal)
- Git is recommended if you want to clone the repository and work with branches.

The project currently uses in-memory storage, so no database installation or configuration is required.

---

## Getting started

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
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If you use Command Prompt instead of PowerShell, activate it with:

```bat
.venv\Scripts\activate.bat
```

### 3. Run the application

No database setup is needed. Once Python is ready, start the interactive simulation:

```bash
python simulation.py
```

---

## Running the simulation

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

1. **Customer:** Enter a customer ID. The simulation will create a profile the first time it sees that ID, or reuse the profile during the current session. You can then create, view, or delete tickets.
2. **Agent:** Enter an agent ID. A new agent profile is created the first time that ID is used. You will also choose the agent's department.
3. **Admin:** View all tickets currently in the system.
4. **Exit:** End the simulation.

Customers, agents, and tickets remain available while the simulation is running. They are not saved after you exit; see [Current limitations](#current-limitations).

---

## Running the tests

The project includes unit tests for the main ticket operations. From the project root, run:

```bash
python -m unittest -v test
```

Or use unittest discovery:

```bash
python -m unittest discover -v
```

The tests create a clean ticket list before each test. They also mock the notification dispatcher so test runs do not produce notification side effects.

The current tests cover scenarios such as:

- A customer creates a ticket.
- An agent assigns and resolves a ticket.
- An already-assigned ticket cannot be assigned again.
- An unassigned ticket cannot be resolved.
- A customer deletes a ticket.
- Resolved tickets appear in history, while open tickets appear in the active list.
- A customer does not see another customer's tickets in their ticket list.

---

## Current limitations

This is a learning project and a command-line simulation, not a production-ready helpdesk system.

- **No permanent storage:** Tickets and profiles are stored in memory. All data is lost when the program exits.
- **No real authentication:** Choosing the customer or agent role in the CLI is only a simulation; it does not verify a user's identity.
- **Authorization needs strengthening:** The service layer should independently verify that a customer owns a ticket before deleting it and that an agent is the one assigned to a ticket before resolving it. A CLI filter alone is not a security boundary.
- **No web interface or API:** Users interact with the application through the terminal.

These limitations are useful opportunities for future practice rather than unexpected behaviour.

---

## Possible next steps

Some ideas for extending the project as you become more comfortable with Python and backend development:

- Add stronger validation and authorization checks inside `ticket_service.py`.
- Save tickets and users in a database such as SQLite or PostgreSQL.
- Add ticket priorities (for example: low, medium, and high).
- Add comments or replies to tickets.
- Add timestamps for assignment and resolution.
- Turn the application into a REST API using Django REST Framework or FastAPI.

---

## A note

This project started as an OOP practice exercise and is intended to stay understandable and easy to experiment with. Feel free to explore the code, change the workflow, add features, and write more tests as you learn.

**Thanks for checking out Mini Helpdesk!**
