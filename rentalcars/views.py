from django.shortcuts import render
from rentalcars.models import cars
from django.contrib.auth.decorators import login_required
from regapp.utils import send_email_view
from rentalcars.forms import carsforms,finalpriceform


# Create your views here.
@login_required(login_url='login')
def rentdet(request):
    seat = request.GET.get('seat')
    carss = cars.objects.none()
    if seat:
        carss = cars.objects.filter(seat_capacity = seat)
    return render(request,"rent/rentdet.html",{'carss':carss})


@login_required(login_url='login')
def details(request,id=0):
    pro=cars.objects.get(id=id)
    print(pro)
    return render(request,"rent/details.html",{'pro':pro})

@login_required(login_url='login')
def details(request,id=0):
    pro=cars.objects.get(id=id)
    print(pro)
    return render(request,"rent/details.html",{'pro':pro})

@login_required(login_url='login')
def cal(request,id=0):
    det=cars.objects.get(id=id)
    seat= det.seat_capacity
    rupee=None
    if seat:
        if (det.fuel_type).lower() == 'petrol':
            rupee = 11 if seat == 5 else 16 if seat == 7 else None
        elif (det.fuel_type).lower() == 'diesel':
            rupee = 9 if seat == 5 else 14 if seat == 7 else None
        else:
            rupee = 13 if seat == 5 else 18 if seat == 7 else None
    
    form=carsforms()
    total_price = None
    if request.method == "POST":
        form=carsforms(request.POST)
        if form.is_valid():
            expected_km =form.cleaned_data['expected_km']
            print(expected_km)
            total_price = rupee * expected_km
    return render(request,"rent/cal.html",{'det':det,'form':form,'rupee':rupee,'total_price':total_price})

@login_required(login_url='login')
def finalprice(request,id=0):
    res=cars.objects.get(id=id)
    rupee=int(request.GET.get('rupee'))

    old_odometer = 8562
    km_allowed_per_day = 300

    fuel_price = {"petrol":102,"diesel":90,"ev":20}
    final_price_value = None
    email=request.user.email
    form1 = finalpriceform()
    if request.method == "POST":
        form1 = finalpriceform(request.POST)
        if form1.is_valid():
            total_no_of_days = form1.cleaned_data['total_no_of_days']
            curr_odometer = form1.cleaned_data['km_drive_now']
            driven_km = curr_odometer - old_odometer

            base_cost = driven_km * rupee

            extra_km_ride = driven_km - (km_allowed_per_day * total_no_of_days)
            extra_cost = 0
            if extra_km_ride > 0:
                extra_cost = extra_km_ride * rupee
            net_cost = base_cost + extra_cost

            fuel_rate = fuel_price.get(res.fuel_type.lower())
            fuel_cost = (driven_km / float(res.miliege)) * fuel_rate


            print(fuel_rate)
            print(fuel_cost)




            if 1 <= extra_km_ride <= 500:
                net_cost = net_cost + (net_cost * 0.02)
            elif extra_km_ride > 500:
                net_cost = net_cost + (net_cost * 0.04)

            final_price_value = net_cost - fuel_cost
            print(final_price_value)
            response = send_email_view(email)
            return response
    return render(request,"rent/finalprice.html",{'res':res,'rupee':rupee,'odometer':old_odometer,'form1':form1,'final_price':(final_price_value),'email':email})

