
from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    ROLES=(("BUYER","Buyer"),
           ("SELLER","Seller"),
           )
    role=models.CharField(max_length=10,choices=ROLES,default="BUYER")

class Buyer(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    address=models.CharField(max_length=200,blank=True)
    phone=models.CharField(max_length=13,blank=True)

class Seller(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="seller")
    gst_no=models.CharField(max_length=20)
    shop=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    phone=models.CharField(max_length=13)
    
    