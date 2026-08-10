from django.shortcuts import render
from carsapp.models import company,products,booktestdrive
from django.contrib.auth.decorators import login_required
from carsapp.forms import productemiform,bookdriveform,driveenquiryform
from django.contrib import messages
from django.shortcuts import redirect
from django.http import HttpResponse
# Create your views here.

@login_required(login_url='login')
def companylist(request):
    comp_names = company.objects.all()
    return render(request,"cars/companylist.html",{'comp_name':comp_names})

@login_required(login_url='login')
def companydetails(request,id=0):
    companies = company.objects.get(id=id)
    print(companies)
    return render(request,"cars/companydetails.html",{'company':companies})

@login_required(login_url='login')
def emi(request,id=0):
    product=products.objects.get(id=id)
    emp_p=None
    if request.method == 'POST':
        form = productemiform(request.POST,instance=product)
        if form.is_valid():
            print(form.cleaned_data['price'])
            print(form.cleaned_data['loan_amount'])
            print(form.cleaned_data['Tensure'])
            price=form.cleaned_data['price']
            loan_amount=form.cleaned_data['loan_amount']
            Tensure=form.cleaned_data['Tensure']

            # a=8.5
            # r=a/12/100
            # n= Tensure*12
            # emp_p=(loan_amount * r *(1+r) ** n)/(1+r)**n-1
            if loan_amount > price:
                print("Enter the valid Amount")
            else:
                if Tensure==1:
                    a=8.5
                    r=a/12/100
                    n=Tensure*12
                    emp_p=(loan_amount * r *(1+r) ** n)/((1+r)**n-1)
                elif Tensure==2:
                    a=9.5
                    r=a/12/100
                    n=Tensure*12
                    emp_p=(loan_amount * r *(1+r) ** n)/((1+r)**n-1)
                elif Tensure==5:
                    a=10.5
                    r=a/12/100
                    n=Tensure*12
                    emp_p=(loan_amount * r *(1+r) ** n)/((1+r)**n-1)
                elif Tensure==7:
                    a=12
                    r=a/12/100
                    n=Tensure*12
                    emp_p=(loan_amount * r *(1+r) ** n)/((1+r)**n-1)
                elif Tensure==10:
                    a=13.5
                    r=a/12/100
                    n=Tensure*12
                    emp_p=(loan_amount * r *(1+r) ** n)/((1+r)**n-1)
                else:
                    print("ERROR")

    else:
        form = productemiform(instance=product)


    return render(request,"cars/emi.html",{'form':form,'emp_p':emp_p},)

@login_required(login_url='login')
def intext(request,id=0):
    prod=products.objects.get(id=id)
    print(prod)
    prod1=products.objects.get(id=id)
    print(prod1)
    pro=products.objects.get(id=id)
    print(pro)
    return render(request,"cars/intext.html",{'prod':prod,'prod1':prod1,'pro':pro})


@login_required(login_url='login')
def calculate(request,id=0):
    cal1=products.objects.get(id=id)
    print(cal1)
    base_price=cal1.price

    road_tax = base_price * 0.08
    rto_charge = base_price * 0.05
    gst = base_price * 0.18
    insurance = base_price * 0.035
    misc = base_price * 0.02

    final_price = base_price + road_tax + rto_charge + gst + insurance + misc

    # final_price= ("%d", int(final_price),grouping=True)
    context = {
        "cal1":cal1,
        "base_price": base_price,
        "road_tax":road_tax,
        "rto_charge":rto_charge,
        "gst":gst,
        'misc':misc,
        "insurance":insurance,
        "final_price":final_price,
    }
    return render(request,"cars/calculate.html",context)

@login_required(login_url='login')
def testdrive(request,id=0):
    product=products.objects.get(id=id)
    form=bookdriveform()
    if request.method == "POST":
        form = bookdriveform(request.POST)

    if form.is_valid():
        test_date = form.cleaned_data["date"]
        test_time = form.cleaned_data["timing"]

        exists = booktestdrive.objects.filter(
            username=request.user.username,
            product_name=product.product_name,
            date=test_date,
            timing=test_time
        ).exists()

        if exists:
            messages.error(request, "You already booked this slot.")
            return redirect("my_bookings")

        booking = form.save(commit=False)
        booking.product_name = product.product_name
        booking.username = request.user.username
        booking.email = request.user.email

        if hasattr(request.user, "userregisteration"):
            booking.phone = request.user.userregisteration.phone
        else:
            booking.phone = 0

        booking.save()
        messages.success(request, "Test drive booked successfully.")
        return redirect("my_bookings")
    return render(request, "cars/testdrive.html", {
    "product": product,
    "form": form
})


@login_required(login_url='login')
def my_bookings(request):
    bookings=booktestdrive.objects.filter(username=request.user.username).order_by("-date")
    return render(request,"cars/my_bookings.html",{"bookings":bookings})

@login_required(login_url='login')
def enquiry(request,id=0):
    product=products.objects.get(id=id)
    success=False
    if request.method == "POST":
        form=driveenquiryform(request.POST)
        print(form)
        if form.is_valid():
            eq=form.save(commit=False)

            eq.username = request.user.username
            eq.phone = request.user.userregisteration.phone
            eq.email = request.user.email

            eq.form = form
            eq.save()
            success = True
            form = driveenquiryform()
            # messages.success(
            #     request,
            #     "👍 Request Received"
            #     "Your request has been recorded.Please wait for our team to contect you"
            # )
    else:
        form = driveenquiryform()

    return render(request,"cars/enquiry.html",{'product':product,'form':form,'success':success})


