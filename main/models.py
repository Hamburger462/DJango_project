from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.TextField(
        verbose_name="Name",
        db_index=True,
        max_length=30
    )
    
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ['name']

class Product(models.Model):
    name = models.TextField(
        verbose_name="Name",
        db_index=True,
        max_length=30
    )
    
    cost = models.DecimalField(
        verbose_name="Cost",
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )
    
    image_url = models.URLField(
        verbose_name="Image",
        blank=True, 
        null=True
    )
    
    published = models.DateTimeField(
        verbose_name="published",
        auto_now_add=True,
        db_index=True,
    )
    
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        null=True,   # optional during seeding
        blank=True
    )
    
    class Meta:
        verbose_name="Product"
        verbose_name_plural="Products"
        ordering = ["-published"]
        
        
# Exemplary model for Cart, it won't be used
# class Cart(models.Model):
#     user_id = models.TextField(
#     verbose_name="user_id",
#     db_index=True,
#     max_length=30
#     )
    
#     product_id = models.ForeignKey(
#         Product,
#         on_delete=models.CASCADE,
#     )