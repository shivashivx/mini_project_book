from django.contrib import admin

# Register your models here.
from .models import Category

class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields={"slug":["category",]}

admin.site.register(Category,CategoryAdmin)