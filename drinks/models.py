from django.db import models

class Drink(models.Model):
    name = models.CharField(max_length=125)
    description = models.CharField(max_length=225)
    
    def __str__(self):
        return self.name