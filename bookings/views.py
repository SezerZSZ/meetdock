from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from spaces.mixins import OwnerOrStaffRequiredMixin
from .forms import ReservationCreateForm, ReservationEditForm
from .models import Reservation
from .tasks import trigger_reservation_email

class ReservationListView(LoginRequiredMixin, ListView):
    model = Reservation
    template_name = 'bookings/reservation_list.html'
    context_object_name = 'reservations'

    def get_queryset(self):
        return Reservation.objects.filter(organizer=self.request.user).select_related('room', 'room__hub')

class ReservationDetailView(LoginRequiredMixin, DetailView):
    model = Reservation
    template_name = 'bookings/reservation_detail.html'
    context_object_name = 'reservation'

class ReservationCreateView(LoginRequiredMixin, CreateView):
    model = Reservation
    form_class = ReservationCreateForm
    template_name = 'bookings/reservation_form.html'
    success_url = reverse_lazy('reservation-list')

    def form_valid(self, form):
        form.instance.organizer = self.request.user
        response = super().form_valid(form)
        trigger_reservation_email(self.object)
        return response

class ReservationUpdateView(OwnerOrStaffRequiredMixin, UpdateView):
    model = Reservation
    form_class = ReservationEditForm
    template_name = 'bookings/reservation_form.html'
    owner_field = 'organizer'
    success_url = reverse_lazy('reservation-list')

class ReservationDeleteView(OwnerOrStaffRequiredMixin, DeleteView):
    model = Reservation
    template_name = 'bookings/reservation_confirm_delete.html'
    owner_field = 'organizer'
    success_url = reverse_lazy('reservation-list')

