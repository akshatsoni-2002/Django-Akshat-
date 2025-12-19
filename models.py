from django.db import models

# Create your models here.


# Create your models here.


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    joined_at = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
