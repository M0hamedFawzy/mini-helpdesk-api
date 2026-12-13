"""Unit tests for the mini helpdesk application.

Run from the project root with:
    python -m unittest -v test

The tests use the real Ticket, Customer, Agent, and ticket_service classes.
Notifications are mocked so the tests do not print/send notification messages.
"""

import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from app.user import Agent, Customer
from app.ticket import Department, Ticket, TicketStatus
import app.ticket_service as ts


class HelpdeskTests(unittest.TestCase):
    def setUp(self):
        # Each test starts with an empty in-memory ticket store.
        ts.list_of_tickets.clear()

        # Prevent notification output/side effects during tests.
        self.notification_patcher = patch.object(ts, "send_notification")
        self.mock_send_notification = self.notification_patcher.start()
        self.addCleanup(self.notification_patcher.stop)

        self.customer = Customer(
            "c-test", "test_customer", "customer@example.com", "Test address"
        )
        self.agent = Agent(
            "a-test", "test_agent", "agent@example.com", Department.NETWORKING
        )

    def create_ticket(self):
        return self.customer.create_ticket()

    def test_customer_can_create_ticket(self):
        ticket = self.create_ticket()

        self.assertIsInstance(ticket, Ticket)
        self.assertEqual(ticket.customer_id, self.customer.customer_id)
        self.assertIn(ticket, ts.list_of_tickets)
        self.assertEqual(ticket.status, TicketStatus.OPEN)
        self.assertEqual(self.mock_send_notification.call_count, 2)

    def test_agent_can_assign_open_ticket(self):
        ticket = self.create_ticket()

        self.agent.assign_ticket(ticket)

        self.assertEqual(ticket.agent_id, self.agent.agent_id)
        self.assertEqual(ticket.status, TicketStatus.IN_PROGRESS)
        self.assertEqual(ticket.dept, Department.NETWORKING)

    def test_ticket_cannot_be_assigned_twice(self):
        ticket = self.create_ticket()
        self.agent.assign_ticket(ticket)
        another_agent = Agent(
            "a-test-2", "another_agent", "another@example.com", Department.NETWORKING
        )

        with self.assertRaises(Exception):
            another_agent.assign_ticket(ticket)

    def test_agent_can_resolve_assigned_ticket(self):
        ticket = self.create_ticket()
        self.agent.assign_ticket(ticket)

        self.agent.resolve_ticket(ticket)

        self.assertEqual(ticket.status, TicketStatus.RESOLVED)
        # Two notifications for creation, then two for resolution.
        self.assertEqual(self.mock_send_notification.call_count, 4)

    def test_unassigned_ticket_cannot_be_resolved(self):
        ticket = self.create_ticket()

        with self.assertRaises(Exception):
            self.agent.resolve_ticket(ticket)

    def test_customer_can_delete_ticket(self):
        ticket = self.create_ticket()

        self.customer.delete_ticket(ticket)

        self.assertNotIn(ticket, ts.list_of_tickets)
        self.assertEqual(len(ts.list_of_tickets), 0)
        # Two notifications for creation and two for deletion.
        self.assertEqual(self.mock_send_notification.call_count, 4)

    def test_resolved_ticket_appears_in_history_not_active_tickets(self):
        ticket = self.create_ticket()
        self.agent.assign_ticket(ticket)
        self.agent.resolve_ticket(ticket)

        history_output = StringIO()
        with redirect_stdout(history_output):
            self.customer.show_tickets_history()

        active_output = StringIO()
        with redirect_stdout(active_output):
            self.customer.show_active_tickets()

        self.assertIn(str(ticket.ticket_id), history_output.getvalue())
        self.assertNotIn(str(ticket.ticket_id), active_output.getvalue())

    def test_open_ticket_appears_in_active_tickets(self):
        ticket = self.create_ticket()

        active_output = StringIO()
        with redirect_stdout(active_output):
            self.customer.show_active_tickets()

        self.assertIn(str(ticket.ticket_id), active_output.getvalue())

    def test_customer_does_not_see_another_customers_ticket(self):
        other_customer = Customer(
            "c-other", "other_customer", "other@example.com", "Another address"
        )
        other_ticket = other_customer.create_ticket()

        active_output = StringIO()
        with redirect_stdout(active_output):
            self.customer.show_active_tickets()

        self.assertNotIn(str(other_ticket.ticket_id), active_output.getvalue())
        self.assertIn("no active tickets", active_output.getvalue().lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
