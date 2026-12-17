from django.shortcuts import render
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView
from .forms import RegisterUserForm, LoginUserForm, EmployeeProfileEditForm
from .models import AppUser, EmployeeProfile

class RegisterView(CreateView):
    model = AppUser
    form_class = RegisterUserForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response

class UserLoginView(LoginView):
    form_class = LoginUserForm
    template_name = 'accounts/login.html'

class UserLogoutView(LogoutView):
    next_page = reverse_lazy('home')

class ProfileDetailView(LoginRequiredMixin, DetailView):
    model = EmployeeProfile
    template_name = 'accounts/profile_detail.html'
    context_object_name = 'profile'

    def get_object(self, queryset=None):
        profile, _ = EmployeeProfile.objects.get_or_create(user=self.request.user)
        return profile

class ProfileEditView(LoginRequiredMixin, UpdateView):
    model = EmployeeProfile
    form_class = EmployeeProfileEditForm
    template_name = 'accounts/profile_edit.html'
    success_url = reverse_lazy('profile-detail')

    def get_object(self, queryset=None):
        profile, _ = EmployeeProfile.objects.get_or_create(user=self.request.user)
        return profile



