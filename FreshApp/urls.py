from django.urls import path
from FreshApp import views

urlpatterns=[
        path('dashboard_page/',views.dashboard_page,name="dashboard_page"),
        path('add_category/',views.add_category,name="add_category"),
        path('save_category/',views.save_category,name="save_category"),
        path('display_category/',views.display_category,name="display_category"),
        path('edit_category/<int:c_id>/',views.edit_category,name="edit_category"),
        path('update_category/<int:cd_id>/',views.update_category,name="update_category"),
        path('delete_category/<int:cat_id>/',views.delete_category,name="delete_category"),
        path('add_products/',views.add_products,name="add_products"),
        path('save_products/',views.save_products,name="save_products"),
        path('display_products/',views.display_products,name="display_products"),
        path('edit_products/<int:p_id>/',views.edit_products,name="edit_products"),
        path('update_products/<int:pd_id>/',views.update_products,name="update_products"),
        path('delete_products/<int:product_id>/',views.delete_products,name="delete_products"),
        path('',views.Admin_Login_Page,name="Admin_Login_Page"),
        path('admin_login/',views.admin_login,name="admin_login"),
        path('admin_logout/',views.admin_logout,name="admin_logout"),
        path('Contact_details/',views.Contact_details,name="Contact_details"),
        path('order_details/',views.order_details,name="order_details"),
        path('cart_details/',views.cart_details,name="cart_details")
]