from products.models import Category

def AllCategory(request):
    cats=Category.objects.all()
    return dict(categories=cats)