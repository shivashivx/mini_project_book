
from django.shortcuts import render,redirect
from credentials.models import User,Seller
from django.http import HttpResponse
from django.contrib import auth

# Create your views here.
def sigin(request):
    if request.method=='POST':
        email=request.POST["email"]
        passwd=request.POST['password']
        user=auth.authenticate(username=email,password=passwd)
        if user is not None:
            auth.login(request,user)
            if user.role=="SELLER":
                return redirect("credentials:seller_dashboard")
            if user.role=="BUYER":
                return redirect("core:index")
        else:
            return HttpResponse("Invalid username and password")
            

    return render(request,"credentials/login.html")

def signup(request):
    if request.method=="POST":
        first_name=request.POST["f_name"]
        last_name=request.POST["l_name"]
        email=request.POST["email"]
        password=request.POST["confirm_passwd"]
        if User.objects.filter(username=email).exists():
            return HttpResponse("Username already exists")
        else:
            User.objects.create_user(username=email,first_name=first_name,last_name=last_name,password=password).save()
            return redirect("credentials:login")
    return render(request,"credentials/register.html")

def logout(request):
    auth.logout(request)
    return redirect("core:index")

def seller_register(request):
    if request.method == "POST":
        first_name = request.POST.get("f_name")
        last_name=request.POST.get("l_name")
        email = request.POST.get("email")
        password = request.POST.get("password")

        gst_no = request.POST.get("gst_no")
        shop = request.POST.get("shop")
        address = request.POST.get("address")
        phone = request.POST.get("phone")

        # Create user
        user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=email,
            email=email,
            password=password,
            is_active=False
        )
        user.role = "SELLER"

        user.save()

        # Create seller profile
        Seller.objects.create(
            user=user,
            gst_no=gst_no,
            shop=shop,
            address=address,
            phone=phone
        )

        return redirect("credentials:login")
    return render(request,"credentials/seller_register.html")


def sellerdashboard(request):
    return render(request,"credentials/seller_dashboard.html")