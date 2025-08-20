from django.db import models


class Category(models.Model):
    categ_name_uz = models.CharField(max_length=100)
    
    

    def __str__(self):
        return self.categ_name_uz



class Product(models.Model):
    
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
    name_uz=models.CharField(max_length=250)
    name_ru=models.CharField(max_length=250,blank=True,null=True)
    description=models.TextField(blank=True,null=True)
    price=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    
    image_url=models.ImageField(upload_to='images')
    has_discount=models.BooleanField(default=False)
    discount_percent=models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name_uz
    
    @property
    def final_price(self):
        if self.has_discount and self.discount_percent>0:
            return self.price - (self.price * self.discount_percent/100)
        return self.price




