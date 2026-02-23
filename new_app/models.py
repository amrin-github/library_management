from django.db import models

# Create your models here.
# book model
class Book(models.Model):
    title = models.CharField(max_length=30)
    author = models.CharField(max_length=20)
    published_date = models.DateField()
    isbn = models.CharField(max_length=20,unique=True)
    category = models.CharField(max_length=20)
    is_available = models.BooleanField(default=True)

