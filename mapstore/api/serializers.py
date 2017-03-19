from rest_framework import serializers
from mapstore.models import (Seller, Store, ShoppingCart, Product, Coupon)


class SellerSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Seller  
        fields = ('user','intro','home_borough','url')

class StoreSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Store  
        fields = ('owner','name','url','desc','location','centroid')


class ShoppingCartSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = ShoppingCart
        fields = ('name','items','shopper','settled','gross_total','net_total','coupon')

class ProductSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Product 
        fields = ('name','store','url','details','price','quantity','sold_out','purchased')

class CouponSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Coupon 
        fields = ('code','url','value','valid')






