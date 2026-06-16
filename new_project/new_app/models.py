from django.db import models

class item(models.Model):
    name = models.CharField()
    description = models.TextField()

    def __str__(self):
        return self.name
    