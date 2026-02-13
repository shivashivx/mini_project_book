from django.shortcuts import render,redirect
from .forms import CategoryForm,ProductForm
from products.models import Category
from products.models import Product
from django.views.generic import CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from django.http import HttpResponse
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from credentials.decorators import seller_required


# Create your views here.
#category

class AddCategory(LoginRequiredMixin,UserPassesTestMixin,CreateView):
    model=Category
    form_class=CategoryForm
    template_name="category/add_category.html"
    success_url=reverse_lazy("core:index")
    login_url = "credentials:signin"

    def test_func(self):
        return self.request.user.role == "SELLER"

def view_category(request):
    Cat=Category.objects.all()
    return render(request,"category/view-category.html",{"catg":Cat})

## products functions

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product=form.save(commit=False)
            product.seller=request.user.seller
            product.save()
            return HttpResponse("New Product Added!")

    else:
        form = ProductForm()
    cat=Category.objects.all()
    return render(request,'products/add_books.html', {'form': form,"categories":cat})


def view_product(request,cat_slug=None):
    if cat_slug:
        prt=Product.objects.filter(category__slug=cat_slug)
    else:
        prt=Product.objects.all()
    return render(request,"products/view_books.html",{"product":prt})

@seller_required
def edit_product(request,prt_id):
    Prt=Product.objects.get(id=prt_id)
    if request.method=="POST":
        form =ProductForm(request.POST,request.FILES,instance=Prt)
        if form.is_valid():
            form.save()
            return HttpResponse("Product updated successfully!")

    else:
        form = ProductForm(instance=Prt)

    categories = Category.objects.all()
    return render(
        request,
        'products/edit_books.html',
        {
            'form': form,
            'product': Prt,
            'categories': categories
        }
    ) 

@seller_required
def delete_product(request,prt_id):
    prt=Product.objects.get(id=prt_id)
    prt.delete()
    return redirect('products:list_product')




@seller_required
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user.seller
            product.save()
            return redirect("products:list_product")
    else:
        form = ProductForm()

    return render(request, "products/add_books.html", {"form": form})