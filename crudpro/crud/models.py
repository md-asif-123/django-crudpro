from django.db import models

class CrudUser(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=50)
    address = models.TextField(max_length=250)
    # user_photo = models.ImageField(upload_to='media/', blank=False, null=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name}"
