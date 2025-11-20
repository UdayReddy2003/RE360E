from django.contrib import admin
from django.db import models
from ckeditor.widgets import CKEditorWidget
from .models import Category,Blog,Comment,ContactInfo,ExclusiveLayout,ListTypes,Listings,ListingImage,Property,PropertyCategory,PropertyImage

class BlogAdmin(admin.ModelAdmin):
    prepopulated_fields={'slug' : ('title',)}
    list_display=('title','category','author','status','is_featured')
    search_fields=('id','title','category__category_name','status')
    list_editable=('is_featured',)
    class Media:
        css = {
            'all': ('css/blog.css',)
        }

class ListingImageInline(admin.TabularInline):  # Inline model to add multiple images in the admin panel
    model = ListingImage
    extra = 1  # Number of empty image fields shown initially

class ListingsAdmin(admin.ModelAdmin):
    inlines = [ListingImageInline]  # Connect images inline with Listings
    list_display = ('title','list_name', 'author', 'created_at')



class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1

class PropertyCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}

class PropertyAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "price", "location", "is_available", "posted_on")
    search_fields = ("title", "location", "owner_name")
    list_filter = ("category", "is_available", "posted_on")
    prepopulated_fields = {"slug": ("title",)}
    list_editable=('is_available',)
    inlines = [PropertyImageInline]  # Allow multiple images inline
    formfield_overrides = {
        models.TextField: {"widget": CKEditorWidget()}  # Enable CKEditor in the admin
    }



# Register your models here.
admin.site.register(Category)
admin.site.register(Blog,BlogAdmin)
admin.site.register(Comment)
admin.site.register(ContactInfo)
admin.site.register(ExclusiveLayout)
admin.site.register(ListTypes)
admin.site.register(Listings,ListingsAdmin)
admin.site.register(ListingImage)
admin.site.register(Property, PropertyAdmin)
admin.site.register(PropertyCategory,PropertyCategoryAdmin)
admin.site.register(PropertyImage)