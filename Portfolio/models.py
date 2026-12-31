from django.db import models

# Create your models here.

class contect(models.Model):
    name = models.CharField(max_length=50)
    email  = models.EmailField()
    job_role = models.CharField(max_length=100)
    message = models.CharField(max_length=500)

    def __str__(self):
        return self.name