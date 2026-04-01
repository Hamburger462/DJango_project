from django.shortcuts import render
from django.http import HttpResponse
from django.core.paginator import Paginator

from rest_framework.decorators import api_view

from main.models import Product

# Create your views here.
def index(request):
    # return HttpResponse("Hello world")
    return render(request, "index.html")

def shop(request):
    products = Product.objects.all()
    
    paginator = Paginator(products, 9)
    if 'page' in request.GET:
        page_num = request.GET['page']
    else:
        page_num = 1
    page = paginator.get_page(page_num)

    context = {"page": page, "products": page.object_list}
    
    return render(request, "shop.html", context)

def cart(request):
    return render(request, "cart.html")

def checkout(request):
    return render(request, "checkout.html")

def contact(request):
    return render(request, "contact.html")