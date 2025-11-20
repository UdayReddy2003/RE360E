"""
URL configuration for BLOG project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from . import views
from blogs import views as BlogsView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name='home'),
    path('category/',include('blogs.urls')),
    path('blogs/<slug:slug>/',BlogsView.blogs,name='blogs'),
    path('search/',BlogsView.search,name='search'),
    path('register/',views.register,name='register'),
    path('login/',views.login,name='login'),
    path('logout/',views.logout,name='logout'),
    path('property_category/<int:pk>/',views.property_by_category,name='property_by_category'),
    #dashboard
    path('dashboard/',include('dashboards.urls')),
    path('about/',views.about,name='about'),
    path('contact_us/',views.contact_us,name='contact_us'),
    path('exclusive/',views.exclusive,name='exclusive'),
    path('exclusive/<int:id>/', views.exclusive_detail, name='exclusive_detail'),
    path('listings/',views.listings,name='listings'),
    path('listings/<str:name>/',views.lists_by_category,name='lists_by_category'),
    path('each_listing/<int:pk>/',views.each_listing,name='each_listing'),
    path('modify/',views.manipulate1,name='manipulate'),
    path('listings/modify/add/',views.add_listing,name='add_listing'),
    path('listings/modify/delete/<int:pk>/',views.delete_listing,name='delete_listing'),
    path('listings/modify/edit/<int:pk>/',views.edit_listing,name='edit_listing'),
    path('properties/',views.properties,name='properties'),
    path('properties/<slug:slug>/',views.eachProperty,name='eachProperty'),
    path('dashboard/properties/add_property/',views.add_property,name='add_property'),
    path('dashboard/properties/delete/<int:pk>/',views.delete_property,name='delete_property'),
    path('dashboard/properties/edit/<int:pk>/',views.edit_property,name='edit_property'),
    path('dashboard/property_categories/add/',views.add_prop_category,name='add_prop_category'),
    path('dashboard/property_categories/delete/<int:pk>',views.delete_prop_category,name='delete_prop_category'),
    path('hyd_region/',views.hyderabad_region,name='hyderabad_region'),
    path('amaravati_region/',views.amaravati_region,name='amaravati_region'),
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
