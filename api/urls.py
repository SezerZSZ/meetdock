from django.urls import path
from .views import RoomListAPIView, RoomDetailAPIView, ReservationListCreateAPIView

urlpatterns = [
    path('rooms/', RoomListAPIView.as_view(), name='api-room-list'),
    path('rooms/<int:pk>/', RoomDetailAPIView.as_view(), name='api-room-detail'),
    path('reservations/', ReservationListCreateAPIView.as_view(), name='api-reservation-list'),
]
