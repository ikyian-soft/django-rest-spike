from django.contrib import admin

from .models import ItemModel
# Register your models here.

class ItemModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']

admin.site.register(ItemModel, ItemModelAdmin)