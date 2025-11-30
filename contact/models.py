from django.db import models

class info(models.Model):
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    adderss = models.CharField(max_length=100)

    def __str__(self):
        return self.email
