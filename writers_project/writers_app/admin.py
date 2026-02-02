from django.contrib import admin

from .models import Book, Writer

admin.site.register(Writer)
admin.site.register(Book)
