from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "status", "borrower_name"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Book title"}),
            "author": forms.TextInput(attrs={"class": "form-control", "placeholder": "Author"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "borrower_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Borrower name (if borrowed)"}),
        }
