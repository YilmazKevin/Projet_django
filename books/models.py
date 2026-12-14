from django.db import models

# Create your models here.

class Author(models.Model):
    last_name = models.CharField(max_length=300)
    first_name = models.CharField(max_length=300)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Book(models.Model):
    title = models.CharField(max_length=300)
    publication_years = models.IntegerField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")

    def __str__(self):
        return self.title


class Reader(models.Model):
    name = models.CharField(max_length=300)
    books = models.ManyToManyField(to=Book ,related_name="readers", blank=True)

    def __str__(self):
        return self.name