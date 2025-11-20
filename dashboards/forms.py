from django import forms
from blogs.models import Category,Blog,ExclusiveLayout,Property,PropertyCategory,PropertyImage
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from ckeditor.widgets import CKEditorWidget

class CategoryForm(forms.ModelForm):
    class Meta:
        model=Category
        fields="__all__"
        
class BlogForm(forms.ModelForm):
    blog_body = forms.CharField(
        widget=CKEditorWidget(config_name='default', attrs={'style': 'width:100%;'}),
        required=False
    )
    class Meta:
        model=Blog
        fields=('title','category','featured_image','short_description','blog_body','status','is_featured')
        

class AddUserForm(UserCreationForm):
    class Meta:
        model=User
        fields=('username','email','first_name','last_name','is_active','is_staff','is_superuser','groups','user_permissions')
        
class EditUserForm(forms.ModelForm):
    class Meta:
        model=User
        fields=('username','email','first_name','last_name','is_active','is_staff','is_superuser','groups','user_permissions')
        
class ExclusiveLayoutForm(forms.ModelForm):
    class Meta:
        model=ExclusiveLayout
        fields=('name','photo','short_description','full_details')
        

