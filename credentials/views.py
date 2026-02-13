

from django.shortcuts import render,redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import auth
from credentials.models import User,Seller,Buyer
from django.db import transaction
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from products.forms import ProductForm
from credentials.decorators import seller_required

# Create your views here.



def register(request):

    if request.method=="POST":
        first_name=request.POST['f_name']
        last_name=request.POST['l_name']
        email=request.POST['email']
        password=request.POST['cnf_passwrd']
        if User.objects.filter(username=email).exists():
            return HttpResponse("Username already exists")
            
        else:
            try:
                with transaction.atomic():
                    
                     User.objects.create_user(username=email,first_name=first_name,last_name=last_name,password=password).save()
                     user=User.objects.get(username=email)
                     Buyer(user=user).save()
           
            except Exception as e:
                print(e)
                messages.info(request,"Error occured please try after sometime")
                return redirect("credentials:signup")
                
        return redirect("credentials:signin")
    return render(request,"credentials/register.html")

def login(request):
    if request.method=="POST":
        user_name=request.POST['usr_name']
        passwrd=request.POST['passwrd']
        user=auth.authenticate(request,username=user_name,password=passwrd)
        print(user)

        if user is not None:
            auth.login(request,user)
            if user.role=="SELLER":
                return redirect("credentials:seller_dashboard")
            if user.role=="BUYER":
                return redirect("core:index")

        else:
            return HttpResponse("invalid user")
        
    return render(request,"credentials/login.html")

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
            is_active=False,
            role="SELLER"
        )
       

        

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

@seller_required
def sellerdashboard(request):

    return render(request,"credentials/seller-dashboard.html")

@login_required
def buyer_profile_update(request):
    # role check (replacement for UserPassesTestMixin)
    if request.user.role != "BUYER":
        return redirect("core:index")

    buyer = get_object_or_404(Buyer, user=request.user)

    if request.method == "POST":
        buyer.address = request.POST.get("address", "")
        buyer.phone = request.POST.get("phone", "")
        buyer.save()
        return redirect("core:index")

    return render(
        request,
        "credentials/buyer_profile_update.html",
        {"buyer": buyer}
    )
