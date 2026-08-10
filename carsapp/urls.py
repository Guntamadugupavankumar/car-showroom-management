from django.urls import path
from carsapp import views

urlpatterns = [
    path('',views.companylist,name='companylist'),
    path('<int:id>',views.companydetails,name='companydetails'),
    path('emi/<int:id>',views.emi,name='emi'),
    path('intext/<int:id>',views.intext,name='intext'),
    path('calculate/<int:id>',views.calculate,name='calculate'),
    path('testdrive/<int:id>',views.testdrive,name='testdrive'),
    path('enquiry/<int:id>',views.enquiry,name='enquiry'),
    path('my-bookings/',views.my_bookings,name='my_bookings')
]