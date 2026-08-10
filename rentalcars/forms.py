from django import forms

class carsforms(forms.Form):
    total_no_of_days =forms.IntegerField()
    expected_km=forms.IntegerField()

class finalpriceform(forms.Form):
    total_no_of_days=forms.IntegerField(label="total no of days")
    km_drive_now=forms.IntegerField(label="current odometer reading")