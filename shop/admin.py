
from django.contrib import admin
from .models import Product, Manufacturer, Tag


@admin.register(Manufacturer)
class ManufacturerAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'website')
    search_fields = ('name', 'country')


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'price',
        'category',
        'manufacturer',
        'status',
        'owner',
    )

    list_filter = (
        'status',
        'category',
        'manufacturer',
        'tags',
    )

    search_fields = ('name', 'description')

    filter_horizontal = (
        'tags',
        'viewed_by_users',
    )
