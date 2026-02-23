"""Forms for handling user input in the workshop app."""
from django import forms

from .models import GuestbookEntry


class GuestbookEntryForm(forms.ModelForm):
    """ModelForm that maps directly to the GuestbookEntry model."""

    class Meta:
        model = GuestbookEntry
        fields = ["name", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name"}),
            "message": forms.Textarea(attrs={"rows": 4, "placeholder": "Say hello..."}),
        }
