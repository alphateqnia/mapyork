from __future__ import unicode_literals

from django.contrib.gis.db import models
from django.utils import timezone
from django.utils.text import slugify 
from django.contrib.auth.models import User
from geocity.models import Borough
from cityster.models import CitySter

# Create your models here.
class Seller(models.Model):
    """
    Model to represent a user who sells items on the MapStore of the MapYork platform
    """
    user = models.OneToOneField(User, related_name="seller", on_delete=models.CASCADE)
    intro = models.TextField(verbose_name="Introduction", 
    help_text="Brief intro about yourself. What should shoppers at the MapStore know about you?")
    home_borough = models.ForeignKey(Borough, related_name="sellers", on_delete=models.CASCADE)
    url = models.SlugField(max_length=120, blank=True)

    def __unicode__(self):
        return "%s from %s" % (self.user.username, self.home_borough.name)

    def get_absolute_url(self):
        """
        Return the absolute URL of this Seller's page in the format: /store/sellers/seller-joe 
        """
        return "/store/sellers/%s" % (self.url)

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.user.get_full_name()[:100])
        super(Seller, self).save(*args **kwargs)


class Store(models.Model):
    """
    Model to represent a single MapCart Store owned by a Seller
    """
    owner = models.ForeignKey(Seller, related_name="stores", on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    url = models.SlugField(max_length=115, blank=True)
    desc = models.TextField(max_length=300, verbose_name="Description",
    help_text="Brief description of what your store is about and what it offers MapStore shoppers.")
    created_date = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(null=True, editable=False)
    location = models.MultiPointField(null=True)
    centroid = models.PointField(null=True)
    objects = models.Manager()

    def __unicode__(self):
        return "%s by %s" %s (self.name, self.owner.get_absolute_url())

    def get_absolute_url(self):
        """
        Return the absolute URL of this Store on MapYork in the form: /store/antiques-store 
        """
        return "/store/%s" % (self.url)

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.name)
        if self.created_date:
            self.last_updated = timezone.now()
        if not self.centroid:
            if self.location:
                self.centroid = self.location.centroid
        super(Store, self).save(*args, **kwargs)

class ShoppingCart(models.Model):
    """
    Model of a 'Shopping Cart' to hold items a buyer intends to purchase
    """
    name = models.CharField(max_length=100, editable=False, blank=True)
    items = models.ManyToManyField("Product", related_name="carts")
    shopper = models.ForeignKey(CitySter, related_name="carts", on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)
    settled = models.BooleanField(default=False)
    gross_total = models.FloatField(verbose_name="Total")
    net_total = models.FloatField(verbose_name="Order Total", null=True)
    coupon = models.CharField(max_length=50, null=True)

    def __unicode__(self):
        return (self.name, self.shopper.get_absolute_url())

    def save(self, *args, **kwargs):
        if not self.url:
            self.name = "%s's shopping cart" % (self.shopper.user.username)
        if self.coupon:
            from mapstore.models import Coupon
            try:
                coupon_obj = Coupon.objects.get(code=self.coupon)
                self.net_total = self.gross_total * coupon_obj.value
            except (Exception, e):
                self.net_total = self.gross_total
        super(ShoppingCart, self).save(*args, **kwargs)

class Product(models.Model):
    """
    A Product is an item for sale in a Store 
    """
    name = models.CharField(max_length=100)
    store = models.ForeignKey(Store, related_name="products", on_delete=models.CASCADE)
    url = models.SlugField(max_length=120, blank=True)
    details = models.TextField(max_length=250,
    help_text="Brief details about what this product is or does.")
    price = models.FloatField()
    quantity = models.PositiveIntegerField(default=0)
    sold_out = models.BooleanField(default=True)
    date_added = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(null=True, editable=False)
    purchased = models.BooleanField(default=False)
    last_purchased = models.DateTimeField(null=True, editable=False)


    def __unicode__(self):
        return "%s: %s" % (self.name, self.price)

    def get_absolute_url(self):
        return "/store/%s/%s" % (self.store.url,self.url)

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.name)
        if self.quantity == 0:
            self.sold_out = True 
        else:
            self.sold_out = False 
        if self.date_added:
            self.last_updated = timezone.now()
        if self.purchased:
            self.last_purchased = timezone.now()
        super(Product, self).save(*args, **kwargs)


class Coupon(models.Model):
    """
    Represents a 'Coupon' or 'Discount Code' that shoppers can use for discounts on a Product's price
    """
    code = models.CharField(max_length=10)
    url = models.SlugField(max_length=15, blank=True)
    value = models.DecimalField(max_digits=3, decimal_places=2)
    date_added = models.DateTimeField(auto_now_add=True)
    last_used = models.DateTimeField(null=True, editable=False)
    valid = models.BooleanField(default=True)
    num_used = models.PositiveIntegerField(default=0, editable=False)

    def __unicode__(self):
        return "%s: %s %s" % (self.code, self.value, self.valid)
    
    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.code)
        if self.pk:
            self.last_used = timezone.now()
        super(Coupon, self).save(*args, **kwargs)

