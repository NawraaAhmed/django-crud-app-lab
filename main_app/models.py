from django.db import models

# Create your models here.

class Perfume(models.Model):
    name = models.CharField(max_length=80, null=True)
    brand = models.CharField(max_length=80, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True)

    def __str__(self):
        return f"{self.name} by {self.brand}"

    class Meta:
       db_table = 'perfume'