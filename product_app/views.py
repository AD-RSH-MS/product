from django.contrib import redirects
from django.shortcuts import render,redirect
from.models import *
# Create your views here.

def products(request):
    if request.method == 'POST':
        obj=Product()
        obj.name = request.POST['name']
        obj.price = request.POST['price']
        obj.quantity = request.POST['quantity']
        obj.image = request.FILES['image']
        obj.save()
    return render(request,'product.html')

def display(request):
    product= Product.objects.all()
    return render(request,'product_display.html',{'products':product})

def details(request,id):
    product= Product.objects.get(id=id)
    return render(request,'details.html',{'products':product})

def delete(request,id):
    product = Product.objects.get(id=id)
    product.delete()
    return redirect('display')
def update(request,id):
    product = Product.objects.get(id=id)
    if request.method == 'POST':
        product.name = request.POST['name']
        product.price = request.POST['price']
        product.quantity = request.POST['quantity']
        if request.FILES.get('image'):
            product.image = request.FILES['image']
        product.save()
        return redirect('display')
    return render(request,'update.html',{'product':product})





