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



