from django.urls import path
from core import views

app_name="core"

urlpatterns=[
    path("",views.home,name="index"),
    path("contact",views.contact,name="contact"),
    # path("",views.base,name="base")
]