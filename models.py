
from django.core.exceptions import ValidationError
# Create your models here.
from django.db import models
from django.db.models import Q


class User(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()

    class Meta:
        db_table = 'users'
        managed = True
        app_label = 'myapp'

    def clean(self):
        if User.objects.filter(Q(name=self.name) | Q(email=self.email)).exclude(pk=self.pk).exists():
            raise ValidationError("A user with the same name or email already exists.")    



class Product(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    price = models.FloatField()

    class Meta:
        db_table = 'products'
        managed = True
        app_label = 'myapp'

    def clean(self):
        if self.price < 0:
            raise ValidationError("Price cannot be negative.")    



class Order(models.Model):
    
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)  
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)  
    quantity = models.IntegerField()

    class Meta:
        db_table = 'orders'
        managed = True
        app_label = 'myapp'

    def clean(self):
        if self.quantity < 0:
            raise ValidationError("Quantity cannot be negative.")    
