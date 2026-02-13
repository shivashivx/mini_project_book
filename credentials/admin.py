from django.contrib import admin

# Register your models here.
from credentials.models import User

admin.site.register(User)