from django.shortcuts import render, get_object_or_404

from .models import Book, Writer

def home(request):
    """Главная страница"""
    writers_count = Writer.objects.count()
    books_count = Book.objects.count()

    context = {
        "writers_count" : writers_count,
        "books_count" : books_count,
    }
    return render(request, "home.html", context)

def writers(request):
    """Функция для получения всех писателей"""
    all_writers = Writer.objects.all()
    return render(request, 'writers.html', {'writers':all_writers})

def get_writer(request, fullname):
    try:
        writer = get_object_or_404(Writer, fullname=fullname)
        return render(request,
                      'about_writer.html',
                      {'writer':writer})
    except Exception as e:
        all_writers = Writer.objects.all()
        return render(request, "writers.html",
                      {"writers":all_writers})

def books(request):
    """ Функция для получения книг """
    all_books = Book.objects.order_by("rating")[::-1]
    return render(request, "books.html", {"books":all_books})

def get_book(request, rate_number):
    try:
        book = Book.objects.order_by("rating")[::-1][rate_number - 1]
        return render(request, "book_details.html",
                      {"book":book})
    except Exception as e:
        all_books = Book.objects.order_by("rating")[::-1]
        return render(request, "books.html",
                      {"books": all_books})





