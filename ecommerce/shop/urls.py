"""
URL configuration for ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path
from shop import views
app_name='shop'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Categories.as_view(),name='categories'),
    path('products/<int:i>',views.Product1.as_view(),name='products'),
    path('productdetails/<int:i>',views.ProductDetail.as_view(),name='productdetails'),
    path('register',views.RegisterView.as_view(),name='Register'),
    path('login',views.LoginView.as_view(),name='Login'),
    path('logout',views.LogoutView.as_view(),name='Logout'),
    path('Add_Product',views.AddProductView.as_view(),name='AddProduct'),
    path('Add_Category',views.AddCategoryView.as_view(),name='AddCategory'),
    path('add_stock/<int:i>',views.AddStockView.as_view(),name='AddStock'),
]
