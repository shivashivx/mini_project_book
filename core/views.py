from django.shortcuts import render,redirect
from credentials.models import Seller
from credentials.models import User
from products.models import Product
# Create your views here.

def home(request):
    products=Product.objects.all()
    return render(request,"core/index.html",{"all_products":products})

def contact(request):
    return render(request,"core/contact_us.html")

def base(request):
    return render(request,"base.html")




