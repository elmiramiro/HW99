
from django.db import models

class Writer(models.Model):
    fullname = models.CharField(max_length=200)
    birth_year = models.IntegerField()
    death_year = models.IntegerField()
    country = models.CharField(max_length=100)
    biography = models.TextField()

    def __str__(self):
        return self.fullname


class Book(models.Model):
    name = models.CharField(max_length=200)
    author = models.ForeignKey(Writer, on_delete=models.CASCADE)
    year = models.IntegerField()
    rating = models.FloatField(default=0.0)
    description = models.TextField()

    def __str__(self):
        return self.name
