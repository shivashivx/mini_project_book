from django.urls import path
from products import views


app_name="products"

urlpatterns=[
    path("add-product",views.addProduct,name="add_product"),
    path("list-products",views.allProducts,name="list_products"),
    path("products-category/<slug:cat_slug>",views.allProducts,name="products_by_category"),

    path("product-detail/<slug:prod_slug>",views.productDetail,name="product_detail"),
    path("edit-product/<slug:prod_slug>",views.editProduct,name="edit_product"),
    path("remove-product/<slug:prod_slug>",views.productDelete,name="delete_product"),
    path("add-product-image",views.addProductImage,name="add_product_image")
]