from django.urls import path
from cart import views

app_name="cart"

urlpatterns=[
    path("add/<int:prt_id>",views.add_cart,name="add_cart"),
    path("",views.cart_detail,name='cart_details'),
    path("add-quantity/<int:item_id>",views.quantity_add,name="add-quantity"),
    path("minus/<int:item_id>",views.quantity_minus,name="minus-quantity"),
    path("delete/<int:item_id>",views.cart_delete,name="cart-delete")
]