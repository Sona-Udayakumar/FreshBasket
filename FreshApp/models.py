from django.db import models

# Create your models here.
class CategoryDb(models.Model):
    Category_Name=models.CharField(max_length=50,null=True,blank=True)
    Description=models.CharField(max_length=50,null=True,blank=True)
    Image=models.ImageField(upload_to="Product image",null=True,blank=True)


class ProductDb(models.Model):
    Cat_Name=models.CharField(max_length=50,null=True,blank=True)
    Product_Name=models.CharField(max_length=50,null=True,blank=True)
    Brand=models.CharField(max_length=50,null=True,blank=True)
    Price=models.CharField(max_length=50,null=True,blank=True)
    Short_Description=models.CharField(max_length=50,null=True,blank=True)
    Detailed_Description=models.CharField(max_length=100,null=True,blank=True)
    Image1=models.ImageField(upload_to="cateory images",null=True,blank=True)
    Image2=models.ImageField(upload_to="cateory images",null=True,blank=True)
    Image3=models.ImageField(upload_to="cateory images",null=True,blank=True)
