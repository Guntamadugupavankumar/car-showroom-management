from django.db import models
from django.contrib.auth.models import User
# from django_recaptcha.fields import ReCaptchaField

# Create your models here.

class UserRegisteration(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)

    #additional fields
    phone=models.IntegerField()
    doorno =models.IntegerField()
    street=models.CharField(max_length=100)
    landmark=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    userpic=models.ImageField(upload_to='userimg/',blank=True,null=True)
    # captcha = ReCaptchaField()
