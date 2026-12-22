
from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import Ticket


class TicketAPITestCase(TestCase):

    def setUp(self):
        self.employee1 = User.objects.create_user(
            username="employee1",
            password="test123"
        )

        self.employee2 = User.objects.create_user(
            username="employee2",
            password="test123"
        )

        self.staff = User.objects.create_user(
            username="staff",
            password="test123",
            is_staff=True
        )

        self.client = APIClient()


    def test_unauthenticated_request(self):
        response = self.client.get('/api/tickets/')

        self.assertIn(
            response.status_code,
            [401, 403]
        )

    def test_create_ticket(self):
        self.client.force_authenticate(
            user=self.employee1
        )

        data = {
            "title": "Laptop issue",
            "description": "Laptop is not working."
        }

        response = self.client.post(
            '/api/tickets/',
            data
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            response.data['created_by'],
            self.employee1.id
        )

        self.assertEqual(
            response.data['status'],
            'open'
        )

    def test_invalid_ticket_creation(self):
        self.client.force_authenticate(
            user=self.employee1
        )

        data = {
            "title": "",
            "description": "Testing invalid ticket"
        }

        response = self.client.post(
            '/api/tickets/',
            data
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_employee_sees_only_own_tickets(self):
        Ticket.objects.create(
            title="Employee 1 Ticket",
            description="First employee ticket",
            created_by=self.employee1
        )

        Ticket.objects.create(
            title="Employee 2 Ticket",
            description="Second employee ticket",
            created_by=self.employee2
        )

        self.client.force_authenticate(
            user=self.employee1
        )

        response = self.client.get('/api/tickets/')

        self.assertEqual(response.status_code, 200)

        self.assertEqual(len(response.data), 1)

        self.assertEqual(
            response.data[0]['created_by'],
            self.employee1.id
        )

    def test_employee_cannot_access_other_ticket(self):
        ticket = Ticket.objects.create(
            title="Private Ticket",
            description="Employee 2 private ticket",
            created_by=self.employee2
        )

        self.client.force_authenticate(
            user=self.employee1
        )

        response = self.client.get(
            f'/api/tickets/{ticket.id}/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

    def test_staff_can_see_all_tickets(self):
        Ticket.objects.create(
            title="Employee 1 Ticket",
            description="First ticket",
            created_by=self.employee1
        )

        Ticket.objects.create(
            title="Employee 2 Ticket",
            description="Second ticket",
            created_by=self.employee2
        )

        self.client.force_authenticate(
            user=self.staff
        )

        response = self.client.get('/api/tickets/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)

    def test_employee_cannot_update_status(self):
        ticket = Ticket.objects.create(
            title="Test Ticket",
            description="Testing employee permissions",
            created_by=self.employee1
        )

        self.client.force_authenticate(
            user=self.employee1
        )

        response = self.client.patch(
            f'/api/tickets/{ticket.id}/status/',
            {"status": "in_progress"}
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

        ticket.refresh_from_db()

        self.assertEqual(ticket.status, 'open')

    def test_staff_can_update_status(self):
        ticket = Ticket.objects.create(
            title="Test Ticket",
            description="Testing staff permissions",
            created_by=self.employee1
        )

        self.client.force_authenticate(
            user=self.staff
        )

        response = self.client.patch(
            f'/api/tickets/{ticket.id}/status/',
            {"status": "in_progress"}
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        ticket.refresh_from_db()

        self.assertEqual(ticket.status, 'in_progress')
