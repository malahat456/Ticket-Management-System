from django.urls import path
from . import views

urlpatterns = [
    path('api/tickets/', views.ticket_list, name='ticket_list'),
    path('api/tickets/<int:pk>/', views.ticket_detail, name='ticket_detail'),
    path(
        'api/tickets/<int:pk>/status/',
        views.update_ticket_status,
        name='update_ticket_status'
    ),
]