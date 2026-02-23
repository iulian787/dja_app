"""Function-based views for the workshop app."""
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from .forms import GuestbookEntryForm
from .models import GuestbookEntry


def home(request: HttpRequest) -> HttpResponse:
    """Home page with a short Django loop explanation."""
    return render(request, "workshop/home.html")


def about(request: HttpRequest) -> HttpResponse:
    """About page explaining project vs app."""
    return render(request, "workshop/about.html")


def guestbook(request: HttpRequest) -> HttpResponse:
    """Handle both GET and POST for the guestbook.

    GET: Show the form and the latest entries.
    POST: Validate input, save, then redirect (POST/Redirect/GET).
    """
    if request.method == "POST":
        # Bind the submitted data to the ModelForm.
        form = GuestbookEntryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("workshop:guestbook")
    else:
        # Unbound form for the initial GET.
        form = GuestbookEntryForm()

    entries = GuestbookEntry.objects.all()
    context = {
        "form": form,
        "entries": entries,
    }
    return render(request, "workshop/guestbook.html", context)


def debug_request(request: HttpRequest) -> HttpResponse:
    """Small debug view that safely shows request metadata.

    We avoid dumping cookies or header values; only keys are shown.
    """
    context = {
        "method": request.method,
        "path": request.path,
        "get_params": request.GET,
        "post_keys": list(request.POST.keys()),
        "header_keys": list(request.headers.keys()),
        "headers_count": len(request.headers),
    }
    return render(request, "workshop/debug_request.html", context)
