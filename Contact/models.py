from django.db import models

class Contact(models.Model):
    contact_name=models.CharField(max_length=50)
    contact_email=models.CharField(max_length=50)
    contact_subject=models.CharField(max_length=20)
    contact_message=models.TextField()
    date_submitted = models.DateTimeField(auto_now_add=True)  # Auto sets on creation

# Create your models here.
