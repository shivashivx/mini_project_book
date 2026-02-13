from django.shortcuts import render,redirect
from credentials.models import Seller
from credentials.models import User
from products.models import Category

# Create your views here.

def home(request):
    cat=Category.objects.all()
    return render(request,"core/home.html",{"catg":cat})


def contact(request):
    return render(request,"core/contact_us.html")