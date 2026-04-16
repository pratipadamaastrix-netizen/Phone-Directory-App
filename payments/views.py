from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from accounts.utils import ensure_user_profile


@login_required
def payment_page(request):
    profile = ensure_user_profile(request.user)

    # If already paid, go to dashboard
    if profile.is_paid_user:
        return redirect("dashboard")

    return render(request, "payments/payment.html")


@login_required
def payment_success(request):
    profile = ensure_user_profile(request.user)

    # Mark user as paid
    profile.is_paid_user = True
    profile.save()

    return render(request, "payments/payment_success.html")


@login_required
def payment_failed(request):
    return render(request, "payments/payment_failed.html")