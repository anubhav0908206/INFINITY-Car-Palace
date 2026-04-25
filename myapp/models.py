from django.db import models
from django.db import models

class details(models.Model):
    
    name = models.CharField(max_length=300)
    contact = models.CharField(max_length=10)
    age = models.IntegerField()
    

class Insurance(models.Model):
    VEHICLE_CHOICES = [
        ('Car', 'Car'),
        ('Bike', 'Bike'),
    ]
    POLICY_TYPE_CHOICES = [
        ('First Party', 'First Party'),
        ('Third Party', 'Third Party'),
    ]

    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=20)
    email = models.EmailField()
    reg_no = models.CharField(max_length=50)
    vehicle_type = models.CharField(max_length=10, choices=VEHICLE_CHOICES)
    policy_type = models.CharField(max_length=20, choices=POLICY_TYPE_CHOICES)

    def __str__(self):
        return f"{self.name} - {self.vehicle_type} ({self.policy_type})"

# Create your models here.
