from django.urls import path
from . import views

urlpatterns = [
    path('',views.dashboard,name='dashboard'),
    path('categories/',views.categories,name='categories'),
    path('categories/add/',views.add_category,name='add_category'),
    path('categories/edit/<int:pk>/',views.edit_category,name='edit_category'),
    path('categories/delete/<int:pk>/',views.delete_category,name='delete_category'),
    path('posts/',views.posts,name='posts'),
    path('posts/add_post/',views.add_post,name="add_post"),
    path('posts/edit_post/<int:pk>/',views.edit_post,name='edit_post'),
    path('posts/delete_post/<int:pk>/',views.delete_post,name='delete_post'),
    path('users/',views.users,name='users'),
    path('users/add',views.add_user,name='add_user'),
    path('users/edit_user/<int:pk>/',views.edit_user,name='edit_user'),
    path('users/delete_user/<int:pk>/',views.delete_user,name='delete_user'),
    path('contacts/',views.contacts,name='contacts'),
    path('exclusive_posts/',views.exclusive_posts,name='exclusive_posts'),
    path('exclusive_posts/add/',views.add_ex_layout,name='add_ex_layout'),
    path('exclusive_posts/edit/<int:pk>/',views.edit_ex_layout,name='edit_ex_layout'),
    path('exclusive_posts/delete/<int:pk>/',views.delete_ex_layout,name='delete_ex_layout'),
    path('properties/',views.properties,name='dash_properties'),
    path('property_categories/',views.prop_categories,name='property_categories'),
]
