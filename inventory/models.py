from django.db import models

# Create your models here.
class ProductModel(models.Model):
    name= models.CharField(max_length=64)
    sku= models.CharField(max_length=32)
    price=models.IntegerField()
    quantity= models.IntegerField()
    suppplier_name= models.CharField(max_length=64)

    def __str__(self):
        return f'{self.name}'

class registarModel(models.Model):
    username=models.CharField(max_length=64)
    
