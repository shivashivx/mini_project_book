from django.urls import path
from credentials import views

app_name="credentials"

urlpatterns=[
    path("login",views.sigin,name="login"),

    path("register",views.signup,name="register"),
    path("seller-register",views.seller_register,name="seller_register"),


    path("logout",views.logout,name="logout"),

    path("seller-dashboard",views.sellerdashboard,name="seller_dashboard")
]