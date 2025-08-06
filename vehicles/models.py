from django.db import models

FUEL_CHOICES = [
    ('petrol', 'Petrol'),
    ('diesel', 'Diesel'),
    ('electric', 'Electric'),
]
class Vehicle(models.Model):
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=50)
    model_year = models.IntegerField() 
    vehicle_type = models.CharField(max_length=50)
    availability = models.BooleanField(default=True)
    image = models.ImageField(upload_to='vehicles/', blank=True, null=True)
    fuel_type = models.CharField(max_length=10, choices=FUEL_CHOICES, default='petrol')

    def __str__(self):
        return f"{self.brand} {self.name} ({self.model_year})"
    

         
