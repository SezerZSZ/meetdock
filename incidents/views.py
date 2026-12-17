from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from spaces.mixins import OwnerOrStaffRequiredMixin
from .forms import MaintenanceTicketCreateForm, MaintenanceTicketUpdateForm
from .models import MaintenanceTicket

class TicketListView(LoginRequiredMixin, ListView):
    model = MaintenanceTicket
    template_name = 'incidents/ticket_list.html'
    context_object_name = 'tickets'

class TicketDetailView(LoginRequiredMixin, DetailView):
    model = MaintenanceTicket
    template_name = 'incidents/ticket_detail.html'
    context_object_name = 'ticket'

class TicketCreateView(LoginRequiredMixin, CreateView):
    model = MaintenanceTicket
    form_class = MaintenanceTicketCreateForm
    template_name = 'incidents/ticket_form.html'
    success_url = reverse_lazy('ticket-list')

    def form_valid(self, form):
        form.instance.reported_by = self.request.user
        return super().form_valid(form)

class TicketUpdateView(OwnerOrStaffRequiredMixin, UpdateView):
    model = MaintenanceTicket
    form_class = MaintenanceTicketUpdateForm
    template_name = 'incidents/ticket_form.html'
    owner_field = 'reported_by'
    success_url = reverse_lazy('ticket-list')

class TicketDeleteView(OwnerOrStaffRequiredMixin, DeleteView):
    model = MaintenanceTicket
    template_name = 'incidents/ticket_confirm_delete.html'
    owner_field = 'reported_by'
    success_url = reverse_lazy('ticket-list')

