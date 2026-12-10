from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.contrib.auth import get_user_model

# Create your models here.

class Perfume(models.Model):
    name = models.CharField(max_length=80, null=True)
    brand = models.CharField(max_length=80, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True)

    def __str__(self):
        return f"{self.name} by {self.brand}"

    class Meta:
       db_table = 'perfume'
       ordering = ['name']

class Review(models.Model):
    reviewer_name = models.CharField(max_length=100)
    rating = models.PositiveBigIntegerField(validators=[
        MaxValueValidator(5),
        MinValueValidator(1)
    ])
    comment = models.TextField(null=True)

    # one-to-many relationship with Perfume model
    perfume = models.ForeignKey(Perfume, on_delete=models.CASCADE, related_name='reviews', null=True)

    # the user who wrote the review
    created_by = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='reviews_created', null=True)

    def __str__(self):
        return f"Review for {self.perfume.name} - Rating: {self.rating} by {self.reviewer_name}"

    class Meta:
        db_table = 'review'
