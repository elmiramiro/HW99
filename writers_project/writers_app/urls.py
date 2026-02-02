from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("writers/", views.writers, name="writers"),
    path("writers/<str:fullname>/", views.get_writer),
    path("books/", views.books, name="books"),
    path("books/<int:rate_number>/", views.get_book),
]


