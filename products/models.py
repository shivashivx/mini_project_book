from django.db import models
from django.utils.text import slugify
from credentials.models import Seller


# Create your models here.

class Category(models.Model):
    category=models.CharField(max_length=70,unique=True)
    image=models.ImageField(upload_to="categories",default="categories/category1.jpg")
    slug=models.SlugField()
    is_active=models.BooleanField(default=True)
    
    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(self.category)
        return super().save(*args,**kwargs)



    def __str__(self):
        return self.category
    
class Product(models.Model):
    name=models.CharField(max_length=200,unique=True)
    seller=models.ForeignKey(Seller,on_delete=models.CASCADE)
    author=models.CharField(max_length=50)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    slug=models.SlugField(unique=True)
    description=models.TextField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    stock=models.PositiveIntegerField()
    image=models.ImageField(upload_to="products",default="product/book.jpg")
    is_active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(self.name)
        return super().save(*args,**kwargs)



class ProductImage(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE,related_name="product_image")
    image=models.ImageField(upload_to="products",default="product/book.jpg")