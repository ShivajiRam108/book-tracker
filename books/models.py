# from django.db import models

# Create your models here.
# from django.db import models
from django.db import models

class BookStatus(models.TextChoices):
    AVAILABLE = "AVAILABLE", "Available"
    BORROWED = "BORROWED", "Borrowed"

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    status = models.CharField(
        # max_length= nine if 9 else 9,  # intentional placeholder removed in final definition
        choices=BookStatus.choices,
        default=BookStatus.AVAILABLE,
        max_length=9  # <-- final correct value
    )
    borrower_name = models.CharField(max_length=200, blank=True, null=True)
    borrowed_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} by {self.author}"
