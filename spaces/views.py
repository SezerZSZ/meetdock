from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import OfficeHubForm, MeetingRoomCreateForm, MeetingRoomEditForm
from .mixins import OwnerOrStaffRequiredMixin
from .models import OfficeHub, MeetingRoom

class HomeView(TemplateView):
    template_name = 'spaces/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_rooms'] = MeetingRoom.objects.filter(is_active=True)[:3]
        context['hubs_count'] = OfficeHub.objects.count()
        context['rooms_count'] = MeetingRoom.objects.filter(is_active=True).count()
        return context

class AboutView(TemplateView):
    template_name = 'spaces/about.html'

class HubListView(ListView):
    model = OfficeHub
    template_name = 'spaces/hub_list.html'
    context_object_name = 'hubs'

class HubCreateView(LoginRequiredMixin, CreateView):
    model = OfficeHub
    form_class = OfficeHubForm
    template_name = 'spaces/hub_form.html'
    success_url = reverse_lazy('hub-list')

class RoomListView(ListView):
    model = MeetingRoom
    template_name = 'spaces/room_list.html'
    context_object_name = 'rooms'

    def get_queryset(self):
        queryset = MeetingRoom.objects.select_related('hub').prefetch_related('amenities')
        hub_id = self.request.GET.get('hub')
        min_cap = self.request.GET.get('capacity')
        if hub_id:
            queryset = queryset.filter(hub_id=hub_id)
        if min_cap and min_cap.isdigit():
            queryset = queryset.filter(capacity__gte=int(min_cap))
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['hubs'] = OfficeHub.objects.all()
        return context

class RoomDetailView(DetailView):
    model = MeetingRoom
    template_name = 'spaces/room_detail.html'
    context_object_name = 'room'

class RoomCreateView(LoginRequiredMixin, CreateView):
    model = MeetingRoom
    form_class = MeetingRoomCreateForm
    template_name = 'spaces/room_form.html'
    success_url = reverse_lazy('room-list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class RoomUpdateView(OwnerOrStaffRequiredMixin, UpdateView):
    model = MeetingRoom
    form_class = MeetingRoomEditForm
    template_name = 'spaces/room_form.html'
    success_url = reverse_lazy('room-list')

class RoomDeleteView(OwnerOrStaffRequiredMixin, DeleteView):
    model = MeetingRoom
    template_name = 'spaces/room_confirm_delete.html'
    success_url = reverse_lazy('room-list')


