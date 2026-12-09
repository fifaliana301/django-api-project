from django.contrib import admin
from .models import Product

# Register your models here.

admin.site.register(Product) #  Registers the Product model in the Django admin interface so you can view, add, edit and delete products from /admin
