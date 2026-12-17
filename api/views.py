from django.shortcuts import render
from rest_framework import generics, permissions
from spaces.models import MeetingRoom
from bookings.models import Reservation
from .serializers import MeetingRoomSerializer, ReservationSerializer

class RoomListAPIView(generics.ListAPIView):
    queryset = MeetingRoom.objects.filter(is_active=True).select_related('hub').prefetch_related('amenities')
    serializer_class = MeetingRoomSerializer
    permission_classes = [permissions.AllowAny]

class RoomDetailAPIView(generics.RetrieveAPIView):
    queryset = MeetingRoom.objects.all()
    serializer_class = MeetingRoomSerializer
    permission_classes = [permissions.AllowAny]

class ReservationListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = ReservationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Reservation.objects.filter(organizer=self.request.user).select_related('room')

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)


# Create your views here.
