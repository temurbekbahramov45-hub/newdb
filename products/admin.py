from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import *

@admin.register(Category)
class Admin_category(ModelAdmin):
    list_display=['categ_name_uz']
    search_fields=['categ_name_uz']




@admin.register(Product)
class Admin_Products(ModelAdmin):
    list_display=['category','name_uz','name_ru','description','price','image_url','has_discount','discount_percent']
    search_fields=['name_uz','description']
# Register your models here.
