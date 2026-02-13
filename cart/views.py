from django.shortcuts import render,redirect
from products.models import Product
from .models import Cart,Cartitem
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
def add_cart(request,prt_id):
    Prt=Product.objects.get(id=prt_id)

    cart, created=Cart.objects.get_or_create(user=request.user)
    item, created=Cartitem.objects.get_or_create(cart=cart,product=Prt)

  

    if not created:
        item.quantity += 1
        item.save()

    return redirect("cart:cart_details")


@login_required
def cart_detail(request):
    cart=Cart.objects.filter(user=request.user).first()
    Item=Cartitem.objects.filter(cart=cart)
    print(cart)

    grand_total = 0
    for items in Item:
        grand_total += items.total_price()

    return render(request,"cart/cart_details.html",{"Cart":cart,"items":Item,"grand_total": grand_total})

@login_required
def quantity_add(request,item_id):
    item=Cartitem.objects.get(id=item_id)
    item.quantity +=1
    item.save()
    return  redirect("cart:cart_details")
@login_required
def quantity_minus(request, item_id):
    i=Cartitem.objects.get(id=item_id)

    if i.quantity >1:
        i.quantity -=1
        i.save()
        
    
    else:
        i.delete()

    return redirect("cart:cart_details")

@login_required
def cart_delete(request, item_id):
    i=Cartitem.objects.get(id=item_id)
    i.delete()
    return redirect("cart:cart_details")

