from django.db import models

# Description du restaurant
class RestoDescription(models.Model):
    description = models.CharField(max_length=100000)

    def __str__(self):
        return self.description
