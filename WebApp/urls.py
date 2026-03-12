from django.urls import path
from WebApp import views

urlpatterns=[
        path('Home/',views.Home_page,name="Home"),
        path('About/',views.About_page,name="About"),
    path('Products/',views.All_products,name="Products"),
    path('Contact/',views.Contact_page,name="Contact"),
    path('filtered_products/<cat_name>/',views.filtered_products,name="filtered_products"),
    path('Single_product/<int:pro_id>/',views.Single_product,name="Single_product"),
    path('Signin_Signup/',views.Signin_Signup,name="Signin_Signup"),
    path('save_registration/',views.save_registration,name="save_registration"),
    path('user_login/',views.user_login,name="user_login"),
    path('user_logout/',views.user_logout,name="user_logout"),
    path('save_contact/',views.save_contact,name="save_contact"),
    path('Help_page/',views.Help_page,name="Help_page"),
    path('Support_page/',views.Support_page,name="Support_page"),
    path('Cart_page/',views.Cart_page,name="Cart_page"),
    path('save_cart/',views.save_cart,name="save_cart"),
    path('cart_delete/<int:c_id>/',views.cart_delete,name="cart_delete"),
    path('Checkout_page/',views.Checkout_page,name="Checkout_page"),
    path('save_checkout/',views.save_checkout,name="save_checkout"),
    path('payment_page/',views.payment_page,name="payment_page")
]