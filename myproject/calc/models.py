from django.db import models

class Emp(models.Model):
    name = models.CharField(max_length=30)
    img = models.ImageField(upload_to='employees/', null=True, blank=True)
    age = models.IntegerField()
    email = models.EmailField(unique=True)


