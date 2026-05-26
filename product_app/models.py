from django.db import models

# Create your models here.
class Product(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=150)
    price = models.IntegerField()
    quantity = models.IntegerField()
    image = models.ImageField(upload_to='products')

    class Meta:
        db_table = 'products'
