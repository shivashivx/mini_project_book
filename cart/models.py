from django.db import models
from credentials.models import User
from  products.models import Product,Category

# Create your models here.

class Cart(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)

    


class Cartitem(models.Model):
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE,)
    product=models.ForeignKey(Product,on_delete=models.CASCADE,)
    quantity=models.PositiveIntegerField(default=1)

    def total_price(self):
        return self.product.price * self.quantity
    
    def __str__(self):
        return self.Cart
    
