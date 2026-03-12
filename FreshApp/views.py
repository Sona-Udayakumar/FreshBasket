from django.shortcuts import render,redirect
from FreshApp.models import CategoryDb,ProductDb
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from django.contrib import messages
from WebApp.models import *

# Create your views here.def dashboard_page(request):
def dashboard_page(request):
    category=CategoryDb.objects.count()
    product=ProductDb.objects.count()
    return render(request,"dashboard.html",{'category':category,'product':product})

def add_category(request):
    return render(request,"add_category.html")

def save_category(request):
    if request.method=="POST":
        cat_name=request.POST.get("category_name")
        des=request.POST.get("description")
        img=request.FILES["image"]
        obj=CategoryDb(Category_Name=cat_name,Description=des,Image=img)
        obj.save()
        messages.success(request,'Category added successfully')
        return redirect(add_category)

def display_category(request):
    data=CategoryDb.objects.all()
    return render(request,"display_category.html",{'data':data})

def edit_category(request,c_id):
    data1=CategoryDb.objects.get(id=c_id)
    return render(request,"edit_category.html",{'data1':data1})

def update_category(request,cd_id):
    if request.method == "POST":
        cat_name = request.POST.get("category_name")
        des = request.POST.get("description")
        try:
            img=request.FILES["image"]
            fs=FileSystemStorage()
            file=fs.save(img.name,img)
        except MultiValueDictKeyError:
            file=CategoryDb.objects.get(id=cd_id).Image
        CategoryDb.objects.filter(id=cd_id).update(Category_Name=cat_name,Description=des,Image=file)
        messages.success(request,'Category updated successfully')
        return redirect(display_category)

def delete_category(request,cat_id):
    category=CategoryDb.objects.filter(id=cat_id)
    messages.success(request, 'Category deleted successfully')
    category.delete()

    return redirect(display_category)

def add_products(request):
    categories=CategoryDb.objects.all()
    return render(request,"add_products.html",{'categories':categories})

def save_products(request):
    if request.method=="POST":
        c_name=request.POST.get("category")
        p_name=request.POST.get("product_name")
        brand=request.POST.get("brand")
        price=request.POST.get("price")
        short=request.POST.get("short_description")
        long=request.POST.get("detailed_description")
        image1=request.FILES["image1"]
        image2=request.FILES["image2"]
        image3=request.FILES["image3"]
        obj1=ProductDb(Cat_Name=c_name,Product_Name=p_name,Brand=brand,Price=price,Short_Description=short,
                       Detailed_Description=long,Image1=image1,Image2=image2,Image3=image3)
        obj1.save()
        messages.success(request,'Product added successfully')
        return redirect(add_products)

def display_products(request):
    data2=ProductDb.objects.all()
    return render(request,"display_products.html",{'data2':data2})

def edit_products(request,p_id):
    categories=CategoryDb.objects.all()
    data3=ProductDb.objects.get(id=p_id)
    return render(request,"edit_products.html",{'data3':data3,'categories':categories})

def update_products(request,pd_id):
    if request.method=="POST":
        c_name=request.POST.get("category")
        p_name=request.POST.get("product_name")
        brand=request.POST.get("brand")
        price=request.POST.get("price")
        short=request.POST.get("short_description")
        long=request.POST.get("detailed_description")
        try:
            image1=request.FILES["image1"]
            fs = FileSystemStorage()
            file1 = fs.save(image1.name,image1)

        except MultiValueDictKeyError:
            file1=ProductDb.objects.get(id=pd_id).Image1
        ProductDb.objects.filter(id=pd_id).update(Cat_Name=c_name,Product_Name=p_name,Brand=brand,Price=price,Short_Description=short,
                       Detailed_Description=long,Image1=file1)

        try:
            image2 = request.FILES["image2"]
            fs = FileSystemStorage()
            file2 = fs.save(image2.name,image2)

        except MultiValueDictKeyError:
            file2 = ProductDb.objects.get(id=pd_id).Image2
        ProductDb.objects.filter(id=pd_id).update(Cat_Name=c_name, Product_Name=p_name, Brand=brand, Price=price,
                                                  Short_Description=short,
                                                  Detailed_Description=long, Image2=file2)

        try:
            image3 = request.FILES["image3"]
            fs = FileSystemStorage()
            file3 = fs.save(image3.name, image3)

        except MultiValueDictKeyError:
            file3 = ProductDb.objects.get(id=pd_id).Image1
        ProductDb.objects.filter(id=pd_id).update(Cat_Name=c_name, Product_Name=p_name, Brand=brand, Price=price,
                                                  Short_Description=short,
                                                  Detailed_Description=long, Image3=file3)
        messages.success(request, 'Product updated successfully')
        return redirect(display_products)


def delete_products(request,product_id):
    product=ProductDb.objects.filter(id=product_id)
    product.delete()
    messages.success(request, 'Product deleted successfully')
    return redirect(display_products)

def Admin_Login_Page(request):
    return render(request,"Admin_Loginpage.html")

def admin_login(request):
    if request.method=="POST":
        uname=request.POST.get("username")
        pswd=request.POST.get("password")
        if User.objects.filter(username__contains=uname).exists():
            data=authenticate(username=uname,password=pswd)
            if data is not None:
                login(request,data)
                request.session['username']=uname
                request.session['password']=pswd
                messages.success(request, 'Welcome to FreshBasket Admin dashboard')
                return redirect(dashboard_page)
            else:
                messages.error(request, 'Password does not match')
                return redirect(Admin_Login_Page)
        else:
            messages.warning(request, 'User does not exist')
            return redirect(Admin_Login_Page)

def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(Admin_Login_Page)

def Contact_details(request):
    data=ContactDb.objects.all()
    return render(request,"Contact_details.html",{'data':data})

def order_details(request):
    data1=OrderDb.objects.all()
    return render(request,"order_details.html",{'data1':data1})

def cart_details(request):
    data3=CartDb.objects.all()
    return render(request,"cart_details.html",{'data3':data3})
