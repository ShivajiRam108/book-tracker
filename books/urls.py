from django.urls import path
from . import views

app_name = "books"

urlpatterns = [
    path("", views.list_books, name="list"),
    path("add/", views.create_book, name="add"),
    path("edit/<int:pk>/", views.update_book, name="edit"),
    path("delete/<int:pk>/", views.delete_book, name="delete"),
]
