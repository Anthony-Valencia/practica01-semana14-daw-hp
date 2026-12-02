from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = [
        ("laptop", "Laptop"),
        ("monitor", "Monitor"),
        ("peripheral", "Periférico"),
        ("component", "Componente"),
    ]

    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.category})"
