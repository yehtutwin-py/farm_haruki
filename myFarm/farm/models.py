from django.db import models

# Create your models here.
class Animal(models.Model):
    name = models.CharField(max_length=100)
    kind = models.CharField(max_length=100)
    age = models.IntegerField()
    sound = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.name} the {self.kind}"
    
class Crop(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=100)
    planted = models.DateField()
    ready = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name} ({self.type})"