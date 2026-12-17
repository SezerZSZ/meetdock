from rest_framework import serializers
from spaces.models import MeetingRoom
from bookings.models import Reservation

class MeetingRoomSerializer(serializers.ModelSerializer):
    hub_name = serializers.ReadOnlyField(source='hub.name')
    amenities = serializers.StringRelatedField(many=True, read_only=True)

    class Meta:
        model = MeetingRoom
        fields = ['id', 'name', 'hub_name', 'floor', 'capacity', 'hourly_rate', 'is_active', 'amenities']

class ReservationSerializer(serializers.ModelSerializer):
    organizer_username = serializers.ReadOnlyField(source='organizer.username')
    room_name = serializers.ReadOnlyField(source='room.name')

    class Meta:
        model = Reservation
        fields = ['id', 'room', 'room_name', 'organizer_username', 'title', 'date', 'start_time', 'end_time', 'status']
        read_only_fields = ['organizer_username', 'status']
