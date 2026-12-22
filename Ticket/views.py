from django.shortcuts import get_object_or_404

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework import status

from .models import Ticket
from .serializers import TicketSerializer


# Helper function for ticket visibility
def visible_tickets(user):

    if user.is_staff:
        return Ticket.objects.all()

    return Ticket.objects.filter(created_by=user)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def ticket_list(request):

    if request.method == 'POST':

        serializer = TicketSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(
                created_by=request.user,
                status='open'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    tickets = visible_tickets(request.user).order_by('-created_at')

    ticket_status = request.query_params.get('status')

    if ticket_status:
        valid_statuses = [choice[0] for choice in Ticket.STATUS_CHOICES]

        if ticket_status not in valid_statuses:
            return Response(
                {"error": "Invalid status"},
                status=status.HTTP_400_BAD_REQUEST
            )

        tickets = tickets.filter(status=ticket_status)

    serializer = TicketSerializer(tickets, many=True)

    return Response(serializer.data, status=status.HTTP_200_OK)


# 3. Retrieve single ticket
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ticket_detail(request, pk):

    ticket = get_object_or_404(
        visible_tickets(request.user),
        pk=pk
    )

    serializer = TicketSerializer(ticket)

    return Response(serializer.data, status=status.HTTP_200_OK)


# 4. Update ticket status (Staff only)

@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def update_ticket_status(request, pk):

    ticket = get_object_or_404(Ticket, pk=pk)

    new_status = request.data.get('status')

    valid_statuses = [choice[0] for choice in Ticket.STATUS_CHOICES]

    if not new_status or new_status not in valid_statuses:
        return Response(
            {"error": "Invalid or missing status"},
            status=status.HTTP_400_BAD_REQUEST
        )

    allowed_transitions = {
        'open': 'in_progress',
        'in_progress': 'resolved',
    }

    expected_status = allowed_transitions.get(ticket.status)

    if new_status != expected_status:
        return Response(
            {"error": "Invalid status transition"},
            status=status.HTTP_400_BAD_REQUEST
        )

    ticket.status = new_status
    ticket.save(update_fields=['status'])

    serializer = TicketSerializer(ticket)

    return Response(serializer.data, status=status.HTTP_200_OK)
