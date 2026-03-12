from django.shortcuts import render,redirect
from FreshApp.models import *
from WebApp.models import *
from django.contrib import messages
import razorpay


def Home_page(request):
    categories=CategoryDb.objects.all()
    return render(request,"Home.html",{'categories':categories})

def About_page(request):
    categories = CategoryDb.objects.all()
    return render(request,"About.html",{'categories':categories})

def All_products(request):
    categories = CategoryDb.objects.all()
    products=ProductDb.objects.all()
    return render(request,"All_products.html",{'products':products,'categories':categories})

def Contact_page(request):
    categories = CategoryDb.objects.all()
    return render(request,"Contact.html",{'categories':categories})

def filtered_products(request,cat_name):
    categories = CategoryDb.objects.all()
    products=ProductDb.objects.filter(Cat_Name=cat_name)
    return render(request,"filtered_products.html",{'products':products,'categories':categories})

def Single_product(request,pro_id):
    categories = CategoryDb.objects.all()
    product=ProductDb.objects.get(id=pro_id)
    return render(request,"Single_product.html",{'product':product,'categories':categories})

def Signin_Signup(request):
    return render(request,"Signin_Signup.html")

def save_registration(request):
    if request.method=="POST":
        username=request.POST.get("username")
        email=request.POST.get("email")
        p1=request.POST.get("password")
        p2=request.POST.get("confirm password")
        obj=User_RegistrationDb(Username=username,Email=email,Password=p1,Confirm_Password=p2)
        if User_RegistrationDb.objects.filter(Username=username).exists():
            return redirect(Signin_Signup)
        else:
            obj.save()
            return redirect(Signin_Signup)
def user_login(request):
    if request.method=="POST":
        uname=request.POST.get("username")
        pswd=request.POST.get("password")
        if User_RegistrationDb.objects.filter(Username=uname,Password=pswd).exists():
            request.session['username']=uname
            request.session['password']=pswd
            messages.success(request,'Welcome to FreshBasket')
            return redirect(Home_page)
        else:
            messages.error(request,'Password does not match')
            return redirect(Signin_Signup)
    else:
        messages.warning(request,'User does not exist')
        return redirect(Signin_Signup)

def user_logout(request):
    del request.session["username"]
    del request.session["password"]
    return redirect(Home_page)

def save_contact(request):
    if request.method=="POST":
        name=request.POST.get("name")
        number=request.POST.get("number")
        email=request.POST.get("email")
        msg=request.POST.get("message")
        obj1=ContactDb(Name=name,Number=number,Email=email,Message=msg)
        obj1.save()
        return redirect(Contact_page)

def Help_page(request):
    categories = CategoryDb.objects.all()
    return render(request,"Help.html",{'categories':categories})

def Support_page(request):
    categories = CategoryDb.objects.all()
    return render(request,"Support.html",{'categories':categories})

def Cart_page(request):
    categories = CategoryDb.objects.all()
    products = CartDb.objects.filter(User_Name=request.session['username'])

    sub_total = 0
    shipping_charge = 0
    total_amount = 0
    for i in products:
        sub_total += i.Total_price

        if sub_total > 100000:
            shipping_charge = 0

        elif sub_total > 50000:
            shipping_charge = 100
        else:
            shipping_charge = 250

            total_amount = sub_total + shipping_charge

    return render(request, "Cart.html", {'categories': categories, 'products': products,
                                         'sub_total': sub_total, 'shipping_charge': shipping_charge,
                                         'total_amount': total_amount})


def save_cart(request):
    if request.method=="POST":
        uname=request.POST.get("uname")
        pname=request.POST.get("pname")
        qty=request.POST.get("quantity")
        price=request.POST.get("price")
        total=request.POST.get("total")
        obj2=CartDb(User_Name=uname,Product_Name=pname,Quantity=qty,Price=price,Total_price=total)
        obj2.save()
        return redirect(Cart_page)

def cart_delete(request,c_id):
    cart=CartDb.objects.filter(id=c_id)
    cart.delete()
    return redirect(Cart_page)

def Checkout_page(request):
    categories = CategoryDb.objects.all()
    products = CartDb.objects.filter(User_Name=request.session['username'])
    sub_total = 0
    shipping_charge = 0
    total_amount = 0
    for i in products:
        sub_total += i.Total_price

        if sub_total > 100000:
            shipping_charge = 0

        elif sub_total > 50000:
            shipping_charge = 100
        else:
            shipping_charge = 250

            total_amount = sub_total + shipping_charge

    return render(request, "Checkout.html", {'categories': categories, 'products': products,
                                             'sub_total': sub_total, 'shipping_charge': shipping_charge,
                                             'total_amount': total_amount
                                             })

def save_checkout(request):
    if request.method=="POST":
        fname=request.POST.get("fname")
        lname=request.POST.get("lname")
        email=request.POST.get("email")
        place=request.POST.get("place")
        address=request.POST.get("address")
        mobile=request.POST.get("mobile")
        pin=request.POST.get("pin")
        username = request.POST.get("username")
        totalprice = request.POST.get("total")
        obj=OrderDb(FirstName=fname,LastName=lname,Email=email,Place=place,Address=address,Mobile=mobile,Pin=pin,Username=username,Totalprice=totalprice)
        obj.save()
        return redirect(payment_page)

def payment_page(request):
    categories = CategoryDb.objects.all()
    customer = OrderDb.objects.order_by('-id').first()
    pay = customer.Totalprice
    amount = int(pay * 100)
    pay_str = str(amount)
    if request.method == "POST":
        order_currency = "INR"
        client = razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT', 'VjHNO5zKeKxz8PYe7VnzwxMR'))
        payment = client.order.create({
            'amount': amount,
            'currency': order_currency
        })
    return render(request, "payment_page.html", {'categories': categories, 'pay_str': pay_str, 'amount': amount})