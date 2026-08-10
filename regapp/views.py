from django.shortcuts import render,redirect
from regapp.forms import UserForm,UserProfileForm,userupdateform,userprofileupdateform
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

# Create your views here.

def regester(request):
    register = False
    if request.method == 'POST':
        form = UserForm(request.POST)
        form1 = UserProfileForm(request.POST,request.FILES)
        if form.is_valid() and form1.is_valid():
            user = form.save()
            user.set_password(user.password)
            user.save()

            profile = form1.save(commit=False)
            profile.user = user
            profile.save()
            register = True
    else:
        form=UserForm()
        form1=UserProfileForm()
    context={
        'form': form,
        'form1':form1,
        'register':register
    }
    return render(request,'regester.html',context)

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username,password=password)

        if user:
            if user.is_active:
                login(request,user)
                return redirect('home')
            else:
                return HttpResponse("user is not active")
        else:
            return HttpResponse("please check the login creds.....!!")
    return render(request,'login.html')

@login_required(login_url='login')
def home(request):
    return render(request,'home.html')

@login_required(login_url='login')
def profile(request):
    
    return render(request,'profile.html')

@login_required(login_url='login')
def user_logout(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def update(request):
    if request.method == 'POST':
        form = userupdateform(request.POST,instance=request.user)
        form1 = userprofileupdateform(request.POST,request.FILES,instance=request.user.userregisteration)
        if form.is_valid() and form1.is_valid():
            user = form.save()
            user.save()

            profile = form1.save(commit=False)
            profile.user = user
            profile.save()
            return redirect('profile')
    else:
        form = userupdateform(instance=request.user)
        form1 = userprofileupdateform(instance=request.user.userregisteration)

    return render(request,"update.html",{'form':form,'form1':form1})
