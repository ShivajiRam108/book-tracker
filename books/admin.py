from django.contrib import admin

# Register your models here.
# from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "author", "status", "borrower_name", "borrowed_at", "created_at")
    list_filter = ("status", "author")
    search_fields = ("title", "author", "borrower_name")
