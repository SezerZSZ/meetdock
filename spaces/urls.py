from django.urls import path
from .views import (
    HomeView, AboutView, HubListView, HubCreateView,
    RoomListView, RoomDetailView, RoomCreateView, RoomUpdateView, RoomDeleteView
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('about/', AboutView.as_view(), name='about'),
    path('hubs/', HubListView.as_view(), name='hub-list'),
    path('hubs/add/', HubCreateView.as_view(), name='hub-create'),
    path('rooms/', RoomListView.as_view(), name='room-list'),
    path('rooms/add/', RoomCreateView.as_view(), name='room-create'),
    path('rooms/<int:pk>/', RoomDetailView.as_view(), name='room-detail'),
    path('rooms/<int:pk>/edit/', RoomUpdateView.as_view(), name='room-edit'),
    path('rooms/<int:pk>/delete/', RoomDeleteView.as_view(), name='room-delete'),
]
