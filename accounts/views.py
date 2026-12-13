
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods
from .forms import UserProfileForm



class UserSignUpView(UserPassesTestMixin, CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
    template_name = "registration/signup.html"

    def test_func(self):
        return (
            self.request.user.is_anonymous
            or self.request.user.is_superuser
        )

    def handle_no_permission(self):
        messages.error(
            self.request,
            "Vous êtes déjà inscrit !"
        )
        return redirect("index")


@login_required
@require_http_methods(["GET", "POST"])
def profile(request):
    if request.method == "POST":
        form = UserProfileForm(request.POST, instance=request.user)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Votre profil a été mis à jour avec succès."
            )
            return redirect("accounts:profile")
    else:
        form = UserProfileForm(instance=request.user)

    return render(request, "accounts/profile.html", {
        "form": form
    })
