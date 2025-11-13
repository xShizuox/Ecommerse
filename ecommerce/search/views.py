from django.shortcuts import render
from django.views import View
from django.db.models import Q
from shop.models import Product
from shop.models import Category

class SearchView(View):
    def get(self, request):
        query = request.GET.get('q')
        print(query)


        if query:
            b=Product.objects.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(price__icontains=query))
            context = {'products':b}
            return render(request, 'search.html', context)

# Create your views here.
