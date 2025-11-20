from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now
from ckeditor.fields import RichTextField
from django.utils.text import slugify
# Create your models here.

class Category(models.Model):
    category_name=models.CharField(max_length=200,unique=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural='categories'
    
    def __str__(self):
        return self.category_name

STATUS_CHOICES = (
    (0,'Draft'),
    (1,'Published')
)

class Blog(models.Model):
    title=models.CharField(max_length=200)
    slug=models.SlugField(max_length=1200,unique=True,blank=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    author=models.ForeignKey(User,on_delete=models.CASCADE)
    featured_image=models.ImageField(upload_to='uploads/%Y/%m/%d')
    short_description=models.TextField(max_length=10000)
    blog_body=RichTextField()
    status=models.IntegerField(choices=STATUS_CHOICES,default=0)
    is_featured=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title


class Comment(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    blog=models.ForeignKey(Blog,on_delete=models.CASCADE)
    comment=models.TextField(max_length=250)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.comment
    
    
class ContactInfo(models.Model):
    name=models.CharField(max_length=20)
    ph_no=models.BigIntegerField()
    email=models.EmailField()
    info=models.TextField(max_length=2000)
    
    def __str__(self):
        return self.name    
    

class ExclusiveLayout(models.Model):
    name = models.CharField(max_length=255)
    photo = models.ImageField(upload_to='uploads/%Y/%m/%d')
    short_description = models.TextField()
    full_details = models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
    
class ListTypes(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Listings(models.Model):
    title = models.CharField(max_length=255)
    author = models.ForeignKey(User, on_delete=models.CASCADE)  # Current user
    list_name = models.ForeignKey(ListTypes, on_delete=models.CASCADE)
    full_description = RichTextField()  # Rich text field for text formatting
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title
    
    
class ListingImage(models.Model):
    listing = models.ForeignKey(Listings, on_delete=models.CASCADE, related_name="images")  # Related to Listings
    image = models.ImageField(upload_to="listing_images/")  # Upload images to 'media/listing_images/'
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for {self.listing.title}"
    


class PropertyCategory(models.Model):
    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    created_at = models.DateTimeField(default=now)  # Default for existing records
    updated_at = models.DateTimeField(auto_now=True)  # Auto-updates on save

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)  # Auto-generate slug from name
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name



class Property(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)
    description = RichTextField()  # CKEditor RichTextField
    category = models.ForeignKey(PropertyCategory, on_delete=models.SET_NULL, null=True, blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    location = models.CharField(max_length=255)
    area_size = models.FloatField(help_text="Size in square feet/meters")
    posted_on = models.DateTimeField(auto_now_add=True)
    owner_name = models.CharField(max_length=255)
    contact_info = models.CharField(max_length=100)
    is_available = models.BooleanField(default=True)

    # Map Integration
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="property_images/")

    def __str__(self):
        return f"Image for {self.property.title}"

