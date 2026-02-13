from django.urls import path
from products import views

app_name="products"

urlpatterns=[
    # category
    path("add-category",views.AddCategory.as_view(),name="add_category"),
    path("view-category",views.view_category,name="list_category"),


    #product
    path("add-product",views.add_product,name="add_product"),

    path("view-product/",views.view_product,name="list_product"),
    path("list-by-category/<slug:cat_slug>/",views.view_product,name="list_by_category"),

    path("edit-product/<int:prt_id>",views.edit_product,name="edit_product"),
    path("delete-product/<int:prt_id>",views.delete_product,name="delete_prt"),

]

