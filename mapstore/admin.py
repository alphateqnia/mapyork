from django.contrib.gis import admin
from mapstore.models import (Seller, Store, ShoppingCart, Product, Coupon)
# Register your models here.

class SellerAdmin(admin.ModelAdmin):
    """
    Admin interface for Seller objects
    """
    fields = []

class StoreAdmin(admin.GISModelAdmin):
    """
    class to represent the admin interface for the MapStore's Store objects
    """
    fields = []

class ShoppingCartAdmin(admin.ModelAdmin):
    """
    class to provide an admin interface for the MapStore's ShoppingCart objects.
    """
    fields = []

class ProductAdmin(admin.ModelAdmin):
    """
    Admin interface for the Product objects of the MapStore app.
    """
    fields = []

class CouponAdmin(admin.ModelAdmin):
    """
    Admin interface representation for the MapStore app's Coupon objects.
    """
    fields = []

admin.site.register(Seller, SellerAdmin)
admin.site.register(Store, StoreAdmin)
admin.site.register(ShoppingCart, ShoppingCartAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(Coupon, CouponAdmin)
