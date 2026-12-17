from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

class OwnerOrStaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    owner_field = 'created_by'

    def test_func(self):
        obj = self.get_object()
        owner = getattr(obj, self.owner_field, None)
        return self.request.user == owner or self.request.user.is_staff
