from django.urls import path
from credentials import views

app_name="credentials"

urlpatterns=[
    path("register",views.register,name="signup"),
    path("login",views.login,name="signin"),
    path("logout",views.logout,name="signout"),
    path("seller-register",views.seller_register,name="seller_register"),
    path("seller-dashboard",views.sellerdashboard,name="seller_dashboard"),
    path("buyer-profile",views.buyer_profile_update,name="buyer_profile"),


]
