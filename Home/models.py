from django.db import models

class Home(models.Model):
    home_title=models.CharField(max_length=50)
    home_des=models.TextField()

# Create your models here.
