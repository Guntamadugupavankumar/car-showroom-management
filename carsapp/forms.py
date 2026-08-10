from django import forms
from carsapp.models import products,booktestdrive,enquiry
# from django.contrib.auth.models import User
# from regapp.forms import UserForm,UserProfileForm


class productemiform(forms.ModelForm):
    product_name=forms.CharField(disabled=True)
    price=forms.IntegerField(disabled=True)

    class Meta:
        model=products
        fields=['product_name','price']
    loan_amount=forms.IntegerField()
    Tensure=forms.IntegerField()

# class BookTestDriveForm(forms.ModelForm):
#     product_name=forms.CharField(disabled=True)
#     username=forms.CharField(disabled=True)
#     phone=forms.IntegerField(disabled=True)
#     email=forms.EmailField(disabled=True)

#     class Meta:
#         model = BookTestDrive
#         fields = ['product_name','username', 'phone', 'email', 'date', 'timing']

class bookdriveform(forms.ModelForm):
    # phone=forms.IntegerField(disabled=True)
    class Meta:
        model = booktestdrive
        fields = ['date','timing']

class driveenquiryform(forms.ModelForm):
    
    class Meta:
        model = enquiry
        fields = ['consern']