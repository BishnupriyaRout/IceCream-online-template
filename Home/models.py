from django.db import models

# Create your models here.
class IceCream(models.Model):
    flavor = models.CharField(max_length=50)
    quantity = models.IntegerField(default=0)
    email = models.EmailField(max_length=254, blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.flavor} {self.quantity} - {self.email}"
