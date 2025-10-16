# from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.utils import timezone
from .models import Book, BookStatus
from .forms import BookForm

def list_books(request):
    status = request.GET.get("status")
    if status in dict(BookStatus.choices):
        books = Book.objects.filter(status=status).order_by("-created_at")
    else:
        books = Book.objects.all().order_by("-created_at")
    context = {
        "books": books,
        "current_status": status,
        "statuses": BookStatus.choices,
    }
    return render(request, "books/book_list.html", context)

def create_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            if book.status == BookStatus.BORROWED and book.borrower_name and not book.borrowed_at:
                book.borrowed_at = timezone.now()
            if book.status == BookStatus.AVAILABLE:
                book.borrower_name = None
                book.borrowed_at = None
            book.save()
            return redirect(reverse("books:list"))
    else:
        form = BookForm()
    return render(request, "books/book_form.html", {"form": form, "mode": "Create"})

def update_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            book = form.save(commit=False)
            if book.status == BookStatus.BORROWED and book.borrower_name and not book.borrowed_at:
                book.borrowed_at = timezone.now()
            if book.status == BookStatus.AVAILABLE:
                book.borrower_name = None
                book.borrowed_at = None
            book.save()
            return redirect(reverse("books:list"))
    else:
        form = BookForm(instance=book)
    return render(request, "books/book_form.html", {"form": form, "mode": "Update"})

def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect(reverse("books:list"))
    return render(request, "books/book_confirm_delete.html", {"book": book})
