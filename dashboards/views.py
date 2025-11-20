from django.shortcuts import render,redirect,get_object_or_404
from blogs.models import Category,Blog,ContactInfo,ExclusiveLayout,Property,PropertyCategory,PropertyImage
from django.contrib.auth.decorators import login_required
from BLOG.views import login
from .forms import CategoryForm,BlogForm,AddUserForm,EditUserForm,ExclusiveLayoutForm
from django.template.defaultfilters import slugify
from django.contrib.auth.models import User

# Create your views here.

@login_required(login_url='login')
def dashboard(request):
    category_count=Category.objects.all().count()
    posts_count=Blog.objects.all().count()
    property_cat_count =PropertyCategory.objects.all().count()
    property_count = Property.objects.all().count()
    context={
        'cat_count' : category_count ,
        'blog_count' : posts_count ,
        'prop_cat_count' : property_cat_count ,
        'prop_count' : property_count ,
    }
    return render(request,'dashboard/dashboard.html',context)

def categories(request):
    return render(request,'dashboard/categories.html')

def  add_category(request):
    if request.method == 'POST':
        form=CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categories')
    else:
        form=CategoryForm()
    context={
        'form' : form ,
    }
    return render(request,'dashboard/add_category.html',context)

def edit_category(request,pk):
    category=get_object_or_404(Category,pk=pk)
    if request.method == 'POST':
        form=CategoryForm(request.POST,instance=category)
        if form.is_valid():
            form.save()
            return redirect('categories')
    form=CategoryForm(instance=category)
    context={
        'form' : form ,
        'category' : category ,
    }
    return render(request,'dashboard/edit_category.html',context)

def delete_category(request,pk):
    category=get_object_or_404(Category,pk=pk)
    category.delete()
    return redirect('categories')

def posts(request):
    posts=Blog.objects.all()
    context={
        'posts' : posts,
    }
    return render(request,'dashboard/posts.html',context)

def  add_post(request):
    if request.method == 'POST':
        form=BlogForm(request.POST,request.FILES)
        if form.is_valid():
            post=form.save(commit=False) #temperory saving the form
            post.author = request.user
            post.save()
            post.slug=slugify(form.cleaned_data['title'])+'-'+str(post.id)
            post.save()
            return redirect('posts')
    else:
        form=BlogForm()
    context={
        'form' : form ,
    }
    return render(request,'dashboard/add_post.html',context)

def edit_post(request,pk):
    post=get_object_or_404(Blog,pk=pk)
    if request.method == 'POST':
        form=BlogForm(request.POST,instance=post)
        if form.is_valid():
            post=form.save(commit=False)
            post.author=request.user
            post.save()
            post.slug=slugify(form.cleaned_data['title'])+'-'+str(post.id)
            post.save()
            return redirect('posts')
    form=BlogForm(instance=post)
    context={
        'form' : form ,
        'post' : post ,
    }
    return render(request,'dashboard/edit_post.html',context)

def delete_post(request,pk):
    post=get_object_or_404(Blog,pk=pk)
    post.delete()
    return redirect('posts')


def users(request):
    users=User.objects.all()
    context={
        'users' : users ,
    }
    return render(request,'dashboard/users.html',context)

def add_user(request):
    if request.method == 'POST':
        form=AddUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users')
    form=AddUserForm()
    context={
        'form' : form ,
    }
    return render(request,'dashboard/add_user.html',context)

def edit_user(request,pk):
    user=get_object_or_404(User,pk=pk)
    if request.method == 'POST':
        form=EditUserForm(request.POST,instance=user)
        if form.is_valid():
            form.save()
            return redirect('users')
    form=EditUserForm(instance=user)
    context={
        'form' : form ,
        'user' : user ,
    }
    return render(request,'dashboard/edit_user.html',context)

def delete_user(request,pk):
    user=get_object_or_404(User,pk=pk)
    user.delete()
    return redirect('users')


def contacts(request):
    cnts=ContactInfo.objects.all()
    print(cnts)
    context={
        'contacts' : cnts ,
    }
    return render(request,'dashboard/contacts.html',context)

def exclusive_posts(request):
    ex_posts=ExclusiveLayout.objects.all()
    context={
        'ex_posts' : ex_posts ,
    }
    return render(request,'dashboard/exclusive_posts.html',context)

def add_ex_layout(request):
    if request.method == 'POST':
        form=ExclusiveLayoutForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('exclusive_posts')
    else:
        form=ExclusiveLayoutForm()
    context={
        'form' : form ,
    }
    return render(request,'dashboard/add_ex_layout.html',context)

def edit_ex_layout(request,pk):
    post=get_object_or_404(ExclusiveLayout,pk=pk)
    if request.method == 'POST':
        form=ExclusiveLayoutForm(request.POST,instance=post)
        if form.is_valid():
            form.save()
            return redirect('exclusive_posts')
    form=ExclusiveLayoutForm(instance=post)
    context={
        'form' : form ,
        'post' : post ,
    }
    return render(request,'dashboard/edit_ex_layout.html',context)


def delete_ex_layout(request,pk):
    post=get_object_or_404(ExclusiveLayout,pk=pk)
    post.delete()
    return redirect('exclusive_posts')


def properties(request):
    properties=Property.objects.all()
    context={
        'properties' : properties ,
    }
    return render(request,'dashboard/properties.html',context)


def prop_categories(request):
    prop_cat=PropertyCategory.objects.all()
    context={
        'prop_cat' : prop_cat ,
    }
    return render(request,'dashboard/property_categories.html',context)