from django.urls import path
from rentalcars import views


urlpatterns = [
    path('',views.rentdet,name='rentdet'),
    path('details/<int:id>',views.details,name='details'),
]