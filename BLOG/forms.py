from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from blogs.models import ContactInfo
from django import forms
from blogs.models import Listings, ListingImage,PropertyImage,Property,PropertyCategory
from ckeditor.widgets import CKEditorWidget

class RegistrationForm(UserCreationForm):
    class Meta:
        model=User
        fields=('email','username','password1','password2')


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactInfo
        fields = ('name', 'email', 'ph_no', 'info')
        
        

class ListingsForm(forms.ModelForm):
    full_description = forms.CharField(widget=CKEditorWidget())  # Enables rich text editor

    class Meta:
        model = Listings
        fields = ('title', 'list_name', 'full_description')  # Removed 'author' since it's assigned in the view

class ListingImageForm(forms.ModelForm):
    class Meta:
        model = ListingImage
        fields = ('image',)  # Only one image per form instance
        
class PropertyForm(forms.ModelForm):
    description = forms.CharField(widget=CKEditorWidget()) 
    class Meta:
        model=Property
        fields=('title','description','category','price','location','area_size','owner_name','contact_info','is_available','latitude','longitude')

class PropertyImageForm(forms.ModelForm):
    class Meta:
        model=PropertyImage
        fields=('image',)
        
class PropertyCategoryForm(forms.ModelForm):
    class Meta:
        model=PropertyCategory
        fields="__all__"
    
        



