from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class company(models.Model):
    name = models.CharField(max_length=100)
    ceo = models.CharField(max_length=100)
    est_year = models.IntegerField()
    origin = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='logos',blank=True,null=True)

    def __str__ (self):
        return self.name

class products(models.Model):
    product_name = models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    price = models.IntegerField()
    seat_capacity = models.IntegerField()
    fuel_type = models.CharField(max_length=100)
    cc = models.IntegerField()
    miliege = models.CharField(max_length=100)
    prod_img = models.ImageField(upload_to='carimg',blank=True,null=True)
    company = models.ForeignKey(company,related_name='companies',on_delete=models.CASCADE)

    def __str__ (self):
        return self.product_name

class productinteriorimgs(models.Model):
    interior = models.ImageField(upload_to='interiorimg',blank=True,null=True)
    product = models.ForeignKey(products,related_name='productsint',on_delete=models.CASCADE)

class productexteriorimgs(models.Model):
    exterior = models.ImageField(upload_to='exteriorimg',blank=True,null=True)
    product = models.ForeignKey(products,related_name='productsext',on_delete=models.CASCADE)

class booktestdrive(models.Model):
    TIME_SLOTS = [
        ("09:00-10:00", "09:00 AM - 10:00 AM"),
        ("10:00-11:00", "10:00 AM - 11:00 AM"),
        ("11:00-12:00", "11:00 AM - 12:00 PM"),
        ("12:00-01:00", "12:00 PM - 01:00 PM"),
        ("02:00-03:00", "02:00 PM - 03:00 PM"),
        ("03:00-04:00", "03:00 PM - 04:00 PM"),
        ("04:00-05:00", "04:00 PM - 05:00 PM"),
        ("05:00-06:00", "05:00 PM - 06:00 PM"),
        ("06:00-07:00", "06:00 PM - 07:00 PM"),

    ]
    product_name=models.CharField(max_length=100)
    username=models.CharField(max_length=100)
    phone=models.IntegerField()
    email=models.EmailField()
    date=models.DateField()
    timing=models.CharField(max_length=100,choices=TIME_SLOTS)
    booked_on=models.DateTimeField(auto_now_add=True)

def __str__(self):
    return f"{self.username} - {self.product_name} - {self.date}"

class enquiry(models.Model):
    username=models.CharField(max_length=100)
    phone=models.IntegerField()
    email=models.EmailField()
    consern=models.TextField()
