from django.shortcuts import render

# Create your views here.

from django.shortcuts import render,redirect
from products.models import Category
from products.models import Product
from django.utils.text import slugify
from django.http import HttpResponse
from products.models import ProductImage
# Create your views here.
def addProduct(request):
    categorys=Category.objects.all()
    if request.method=="POST":
        product=request.POST["product"]
        category=request.POST["category"]
        author=request.POST['author']
        price=request.POST["price"]
        description=request.POST["description"]
        stock=request.POST["stock"]
        image=request.FILES.get("image")
        slug=slugify(product)
        my_category=Category.objects.get(id=category)
        Product.objects.create(
            seller=request.user.seller, 
         name=product,category=my_category,description=description,price=price,stock=stock,slug=slug,image=image,author=author).save()
        return redirect("products:list_products")
    return render(request,"products/add_product.html",{"categories":categorys})

def allProducts(request,cat_slug=None):
    categories=Category.objects.all()
    if cat_slug is not None:
        products=Product.objects.filter(category__slug=cat_slug)
    else:
        products=Product.objects.all()
    return render(request,"products/list_products.html",{"all_products":products,"categories":categories})

def productDetail(request,prod_slug):
    product=Product.objects.get(slug=prod_slug)
    images=ProductImage.objects.filter(product=product)
    return render(request,"products/product_details.html",{"prod":product,"images":images})

def editProduct(request,prod_slug):
    product=Product.objects.get(slug=prod_slug)
    categorys=Category.objects.all()
    if request.method=="POST":
        new_product=request.POST["product"]
        prod_category=request.POST["category"]
        price=request.POST["price"]
        description=request.POST["description"]
        stock=request.POST["stock"]
        slug=slugify(new_product)
        my_category=Category.objects.get(id=prod_category)
        product.name=new_product
        product.category=my_category
        product.price=price
        product.description=description
        product.stock=stock
        product.slug=slug
        image=request.FILES.get("image")
        if image:
            product.image=image
        product.save()
        return redirect("products:product_detail",product.slug)

    return render(request,"products/edit_product.html",{"prod":product,"categories":categorys})


def productDelete(request,prod_slug):
    prod=Product.objects.get(slug=prod_slug)
    prod.delete()
    return redirect("products:list_products")

def addProductImage(request):
    all_products=Product.objects.all()
    if request.method=="POST":
        prod=request.POST["product"]
        image=request.FILES['prod_image']
        product=Product.objects.get(slug=prod)
        ProductImage(product=product,image=image).save()
        return redirect("products:list_products")
    return render(request,"products/add_product_image.html",{"products":all_products})