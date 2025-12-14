from django.http import HttpResponse
from django.shortcuts import render
from .models import Product

# Create your views here.
# /products/ -> index view
# Uniform Resource Locator (Address)
def index(request):
    product = Product.objects.all() 
    return render(request, 'index.html', {'products': product}) 


def new(request):
    return HttpResponse("This is a new view in products app.")

