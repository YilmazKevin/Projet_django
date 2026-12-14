from django.contrib import admin

from .models import Author, Reader, Book

admin.site.register(Author)
admin.site.register(Reader)
admin.site.register(Book)
# Register your models here.
