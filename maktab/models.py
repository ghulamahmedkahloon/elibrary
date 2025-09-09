from django.db import models

# Create your models here.
class EBooksModel(models.Model):
    title = models.CharField(max_length=100)
    summary = models.TextField()
    pages = models.IntegerField() # Check it before running
    pdf = models.FileField(upload_to='pdfs/')
    author = models.CharField(max_length=80)
    category = models.CharField(max_length=80)
    author_id = models.IntegerField(default=0)

    def __str__(self):
        return self.title # Check it before running
    
