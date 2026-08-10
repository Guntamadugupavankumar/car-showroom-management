from django.contrib.auth.models import User
from regapp.models import UserRegisteration
from django import forms
from django_recaptcha.fields import ReCaptchaField


class UserForm(forms.ModelForm):
    password=forms.CharField(max_length=100,widget=forms.PasswordInput)
    class Meta:
        model=User   
        # fields='__all__'
        fields=['username','email','password']

class UserProfileForm(forms.ModelForm):
    class Meta:
        model= UserRegisteration
        fields=['phone','doorno','street','landmark','city','state','userpic']
    captcha = ReCaptchaField()

class userupdateform(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','email']

class userprofileupdateform(forms.ModelForm):
    class Meta:
        model=UserRegisteration
        fields=['phone','doorno','street','landmark','city','state','userpic']