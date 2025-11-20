from django.http import HttpResponse
from django.shortcuts import render,redirect,get_object_or_404
from blogs.models import Category,Blog,ExclusiveLayout,Listings,ListTypes,ListingImage,Property,PropertyCategory,PropertyImage
from .forms import RegistrationForm,ContactForm,ListingsForm, ListingImageForm,PropertyForm,PropertyImageForm,PropertyCategoryForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth
from django.contrib.auth.decorators import login_required
from decimal import Decimal
from django.db.models import Q
from django.core.paginator import Paginator
from django.http import JsonResponse


def home(request):
    featured_posts=Blog.objects.filter(is_featured=True,status=1).order_by('-updated_at')
    posts=Blog.objects.filter(is_featured=True,status=1).order_by('-updated_at')
    exclusive_layout = ExclusiveLayout.objects.last()
    properties=Property.objects.all().order_by('-posted_on')
    try:
        technology_category = Category.objects.get(category_name='Technology')
        real_estate_category=Category.objects.get(category_name='RealEstate')
        tech = Blog.objects.filter(category=technology_category).order_by('-updated_at')
        real_estate=Blog.objects.filter(category=real_estate_category).order_by('-updated_at')
    except Category.DoesNotExist:
        tech = Blog.objects.none()
        real_estate=Blog.objects.none()
    context = {
        'featured_posts' : featured_posts ,
        'posts' : posts ,
        'exclusive_layout' : exclusive_layout ,
        'tech' : tech ,
        'properties' : properties ,
        'real_estate' : real_estate ,
    }
    return render(request,'home.html',context)

def register(request):
    if request.method == 'POST':
        form=RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=RegistrationForm()
    context={
        'form' : form ,
    }
    return render(request,'register.html',context)

def login(request):
    if request.method == "POST":
        form=AuthenticationForm(request,request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=auth.authenticate(username=username,password=password)
            if user is not None:
                auth.login(request,user)
            return redirect('home')
    else:
        form=AuthenticationForm()
    context={
        'form' : form ,
    }
    return render(request,'login.html' , context)


def logout(request):
    auth.logout(request)
    return redirect('home')


def about(request):
    return render(request,'about.html')


def contact_us(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  # Save the data to the model
            return redirect('home')  # Redirect to a success page after submission
    else:
        form = ContactForm()
    context={
        'form' : form ,
    }
    return render(request, 'contact_us.html',context)

def exclusive(request):
    obs=ExclusiveLayout.objects.all().order_by('-updated_at')
    context={
        'obs' : obs ,
    }
    return render(request,'exclusive.html',context)

def exclusive_detail(request, id):
    layout = get_object_or_404(ExclusiveLayout, id=id)
    return render(request, 'exclusive_detail.html', {'layout': layout})

def listings(request):
    list_type_count=ListTypes.objects.all().count
    lists_count=Listings.objects.all().count
    lists=ListTypes.objects.all()
    print(lists)
    context={
        'list_type_count' : list_type_count,
        'lists_count' : lists_count ,
        'lists' :lists ,
    }
    return render(request,'listings/listings.html',context)

def lists_by_category(request,name):
    obs=Listings.objects.filter(list_name__name=name)
    lists=ListTypes.objects.all()
    context={
        'ready_obs' : obs ,
        'lists' :lists ,
        'name' : name ,
    }
    return render(request,'listings/lists_by_category.html',context)

def each_listing(request,pk):
    list=get_object_or_404(Listings,pk=pk)
    print(list)
    context={
        'list' : list ,
    }
    return render(request,'listings/each_listing.html',context)

def manipulate1(request):
    lists=Listings.objects.all()
    lists1=ListTypes.objects.all()
    context={
        'posts' : lists ,
        'lists' : lists1 ,
    }
    return render(request,'listings/lists.html',context)

def add_listing(request):
    if request.method == 'POST':
        listing_form = ListingsForm(request.POST)
        images = request.FILES.getlist('images')  # Get list of uploaded images

        if listing_form.is_valid():
            listing = listing_form.save(commit=False)
            listing.author = request.user  # Assign current logged-in user
            listing.save()  # Save the listing

            # Save each uploaded image separately
            for image in images:
                ListingImage.objects.create(listing=listing, image=image)

            return redirect('listings')  # Redirect to the listings page

    else:
        listing_form = ListingsForm()
    
    return render(request, 'listings/add_listing.html', {'listing_form': listing_form})


def delete_listing(request,pk):
    obj=get_object_or_404(Listings,pk=pk)
    obj.delete()
    return redirect('listings')

def edit_listing(request,pk):
    post=get_object_or_404(Listings,pk=pk)
    if request.method == 'POST':
        form=ListingsForm(request.POST,instance=post)
        if form.is_valid():
            post=form.save(commit=False)
            post.author=request.user
            post.save()
            return redirect('listings')
    form=ListingsForm(instance=post)
    context={
        'listing_form' : form ,
        'post' : post ,
    }
    return render(request,'listings/edit_listing.html',context)

def properties(request):
    
    properties=Property.objects.all().order_by('-posted_on')
    categories=PropertyCategory.objects.all()
    
    price_filter = request.GET.get('price', None)
    category_filter = request.GET.get('category', None)
    location_query = request.GET.get('location', '')
    
    if location_query:
        properties = Property.objects.filter(Q(location__icontains=location_query))
    
    if price_filter:
        try:
            price_filter = Decimal(price_filter)  # Convert to Decimal
            properties = properties.filter(price__lte=price_filter.quantize(Decimal('0.01')))  # Ensure proper precision
        except:
            pass

    if category_filter:
        properties = properties.filter(category_id=category_filter)
        
    
    context={
        'properties' : properties ,
        'categoriess' : categories ,
    }
    return render(request,'properties.html',context)


def eachProperty(request,slug):
    property_obj=get_object_or_404(Property,slug=slug)
    context={
        'property' : property_obj,
    }
    return render(request,'property_detail.html',context)


def add_property(request):
    if request.method == "POST":
        property_form = PropertyForm(request.POST)
        
        if property_form.is_valid():
            property_instance = property_form.save()  # Save property first
            
            # Get multiple images from the request
            images = request.FILES.getlist('images')  # Ensure 'images' matches input name in template
            
            for img in images:
                PropertyImage.objects.create(property=property_instance, image=img)

            return redirect("properties")  # Redirect after successful submission

    else:
        property_form = PropertyForm()
        
    return render(request,'dashboard/add_property.html',{'property_form' : property_form ,})

def delete_property(request,pk):
    obj=get_object_or_404(Property,pk=pk)
    obj.delete()
    return redirect('properties')

def edit_property(request,pk):
    post=get_object_or_404(Property,pk=pk)
    if request.method == 'POST':
        form=PropertyForm(request.POST,instance=post)
        if form.is_valid():
            form.save()
            return redirect('properties')
    form=PropertyForm(instance=post)
    context={
        'form' : form ,
        'post' : post ,
    }
    return render(request,'dashboard/edit_property.html',context)


def add_prop_category(request):
    if request.method == 'POST':
        form=PropertyCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('properties')
    else:
        form=PropertyCategoryForm()
    context={
        'form' : form ,
    }
    return render(request,'dashboard/add_prop_category.html',context)


def delete_prop_category(request,pk):
    obj=get_object_or_404(PropertyCategory,pk=pk)
    obj.delete()
    return redirect('properties')

def property_by_category(request,pk):
    properties=Property.objects.filter(category=pk).order_by('-posted_on')
    try:
        cat_name=PropertyCategory.objects.get(pk=pk)
    except:
        return redirect('properties')
    context={
        'properties' : properties ,
        'category' : cat_name ,
    }
    return render(request,'property_by_category.html',context)

def hyderabad_region(request):
    return render(request,'hyd_region.html')

def amaravati_region(request):
    return render(request,'amaravati.html')
