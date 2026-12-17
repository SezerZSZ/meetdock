from django.urls import path
from .views import TicketListView, TicketDetailView, TicketCreateView, TicketUpdateView, TicketDeleteView

urlpatterns = [
    path('', TicketListView.as_view(), name='ticket-list'),
    path('report/', TicketCreateView.as_view(), name='ticket-create'),
    path('<int:pk>/', TicketDetailView.as_view(), name='ticket-detail'),
    path('<int:pk>/edit/', TicketUpdateView.as_view(), name='ticket-edit'),
    path('<int:pk>/delete/', TicketDeleteView.as_view(), name='ticket-delete'),
]
