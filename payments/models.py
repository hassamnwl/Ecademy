from django.db import models

# Create your models here.


class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    mobile = models.CharField(max_length=10)
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    PLAN_CHOICES = (
        ('Basic', 'Basic'),
        ('Standard', 'Standard'),
        ('Premium', 'Premium'),
    )

    plan = models.CharField(max_length=10, choices=PLAN_CHOICES)
    amount = models.IntegerField()
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=100, default="Pending")


    def __str__(self):
        return self.name

