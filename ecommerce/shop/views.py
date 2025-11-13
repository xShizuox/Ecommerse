from itertools import product

from django.shortcuts import render,redirect
from django.views import View
from shop.models import Category,Product
from shop.forms import RegisterForm,LoginForm,AddCategoryForm,AddProductForm,AddStockForm
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages

# Create your views here
class Categories(View):
    def get(self,request):
        c=Category.objects.all()
        context={'categories':c}
        return render(request,'category.html',context)

class Product1(View):
    def get(self,request,i):
        c=Category.objects.get(id=i)
        context={'categories':c}
        return render(request,'products.html',context)

class ProductDetail(View):
    def get(self,request,i):
        p=Product.objects.get(id=i)
        context={'product':p}
        return render(request,'productdetails.html',context)


class RegisterView(View):
        def get(self, request):
            form_instance = RegisterForm()
            context = {'form': form_instance}
            return render(request, 'register.html', context)

        def post(self, request):
            form_instance = RegisterForm(request.POST)
            if form_instance.is_valid():
                form_instance.save()
                return redirect('shop:Login')
            else:
                context = {'form': form_instance}
                return render(request, 'register.html', context)

class LoginView(View):
        def get(self, request):
            form_instance = LoginForm()
            context = {'form': form_instance}
            return render(request, 'login.html', context)

        def post(self, request):
            form_instance = LoginForm(request.POST)
            if form_instance.is_valid():
                u = form_instance.cleaned_data['username']
                p = form_instance.cleaned_data['password']
                user = authenticate(username=u, password=p)
                if user and user.is_superuser == True:
                    login(request, user)
                    return redirect('shop:categories')
                elif user and user.is_superuser == False:
                    login(request, user)
                    return redirect('shop:categories')
                else:
                    messages.error(request, "Invalid user credentials")
                    return render(request, 'login.html', {'form': form_instance})
            else:
                context = {'form': form_instance}
                return render(request, 'login.html', context)

class LogoutView(View):
        def get(self, request):
            logout(request)
            return redirect('shop:Login')


class AddProductView(View):
    def get(self, request):
        form_instance = AddProductForm()
        context = {'form': form_instance}
        return render(request, 'addproduct.html', context)

    def post(self, request):
        form_instance = AddProductForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:categories')
        else:
            context = {'form': form_instance}
            return render(request, 'addproduct.html', context)


class AddCategoryView(View):
    def get(self, request):
        form_instance = AddCategoryForm()
        context = {'form': form_instance}
        return render(request, 'addcategory.html', context)

    def post(self, request):
        form_instance = AddCategoryForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:categories')
        else:
            context = {'form': form_instance}
            return render(request, 'addcategory.html', context)


class AddStockView(View):
    def post(self, request,i):
        p=Product.objects.get(id=1)
        form_instance = AddStockForm(request.POST,instance=p)

        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:categories')
        else:
            print('error')
            return render(request, 'addstock.html', {'form': form_instance})

    def get(self, request,i):
            p=Product.objects.get(id=1)
            form_instance = AddStockForm(request.POST,instance=p)
            context = {'form': form_instance}
            return render(request, 'addstock.html', context)
