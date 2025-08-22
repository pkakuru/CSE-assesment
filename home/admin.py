from django.contrib import admin
from .models import Product

# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "category", "price", "quantity", "color", "created_at", "updated_at")
    search_fields = ("name", "category", "color")
    list_filter = ("category", "created_at")
    ordering = ("-created_at",)
