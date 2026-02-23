"""Database models for the workshop app."""
from django.db import models


class GuestbookEntry(models.Model):
    """A tiny guestbook entry for learning CRUD basics."""

    name = models.CharField(max_length=80)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.name}: {self.message[:30]}"
