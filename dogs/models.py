from django.db import models

class Dog(models.Model):

    SIZE_CHOICES = [
        ('small', 'Small'),
        ('medium', 'Medium'),
        ('large', 'Large')
    ]

    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female')
    ]

    name = models.CharField(max_length=100)
    breed = models.CharField(max_length=100)
    age = models.IntegerField()
    size = models.CharField(max_length=20, choices=SIZE_CHOICES)
    weight = models.FloatField()
    color = models.CharField(max_length=50)

    vaccinated = models.BooleanField(default=False)
    adopted = models.BooleanField(default=False)

    energy = models.IntegerField(default=5)
    gender = models.CharField(max_length=20, choices=GENDER_CHOICES)

    def __str__(self):
        return self.name