# from urllib import request
# from contextlib import contextmanager
# from django.template import Context

from django.shortcuts import redirect, render

from .models import Product, Category

# Create your views here.

def home(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    context = {'products': products, 'categories': categories}
    return render(request,'index.html', context)

def insertdata(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        category_id = request.POST.get('category')
        stock = request.POST.get('stock')
        category = Category.objects.get(id=category_id)
        product = Product(name=name, description=description, price=price, category=category, stock=stock)
        product.save()
        return redirect('/')
    categories = Category.objects.all()
    return render(request,'index.html', {'categories': categories})

def updatedata(request, id):
    product = Product.objects.get(id=id)
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        product.price = request.POST.get('price')
        product.stock = request.POST.get('stock')
        category_id = request.POST.get('category')
        product.category = Category.objects.get(id=category_id)
        product.save()
        return redirect('/')
    categories = Category.objects.all()
    context = {"product": product, "categories": categories}
    return render(request,'edit.html', context)

def deletedata(request, id):
    product = Product.objects.get(id=id)
    product.delete()
    return redirect('/')

def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'product_detail.html', {'product': product})

def login(request):
    if request.method == 'POST':
        return redirect('/')
    return render(request,'login.html')

def signup(request):
    if request.method == 'POST':
        return redirect('/')
    return render(request,'signup.html')

def product_add(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        category_id = request.POST.get('category')
        stock = request.POST.get('stock')
        category = Category.objects.get(id=category_id)
        product = Product(name=name, description=description, price=price, category=category, stock=stock)
        product.save()
        return redirect('/')
    categories = Category.objects.all()
    return render(request,'index.html', {'categories': categories})   




    
