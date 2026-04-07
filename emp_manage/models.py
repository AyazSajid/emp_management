from django.db import models


class Employee(models.Model):

    employeeid = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Testimonial(models.Model):

    name = models.CharField(max_length=100)
    testimonial = models.TextField()
    picture = models.ImageField(upload_to="testimonial/")
    rating = models.IntegerField()   # 👈 ImageField galat tha

    def __str__(self):
        return self.name