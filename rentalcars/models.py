from django.db import models

# Create your models here.
class cars(models.Model):
    fuel=[
        ('petrol','PETROL'),
        ('disel','DIESEL'),

        ('ev','EV')
    ]
    cap=[
        (5,5),
        (7,7),
        (6,6),
    ]
    transmission=[
        ('auto','AUTO'),
        ('manual','MANUAL')
    ]



    car_name=models.CharField(max_length=100)
    company=models.CharField(max_length=100)
    color=models.CharField(max_length=100)
    fuel_type=models.CharField(max_length=100,choices=fuel)
    seat_capacity=models.IntegerField(choices=cap)
    transmission_type=models.CharField(max_length=100,choices=transmission)
    total_km_driven=models.IntegerField()
    amminities=models.TextField()
    bootspace=models.IntegerField()
    rating=models.IntegerField()
    carimg=models.ImageField(upload_to='carimg/',blank=True,null=True)
    # company = models.ForeignKey(company,related_name='companies',on_delete=models.CASCADE)


    def _str_(self):
        return self.car_name