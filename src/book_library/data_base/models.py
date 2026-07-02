from django.db import models

# Create your models here.

class Library(models.Model):
    book_id = models.AutoField(primary_key=True)
    book_name = models.CharField(max_length=100)
    author_name = models.CharField(max_length=100)
    book_price = models.IntegerField()
    
    class Meta:
        ordering = ['book_name']
    
    def __str__(self):
        return f'{self.book_id} - {self.book_name}'