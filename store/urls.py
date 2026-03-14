from django.urls import path
from . import views

urlpatterns = [

    path('', views.login_view, name='login'),   # root opens login

    path('home/', views.home, name='home'),

    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),

    path('product/<int:id>/', views.product_detail, name='product_detail'),

    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),

    path('cart/', views.cart, name='cart'),

    path('increase/<int:id>/', views.increase_quantity, name='increase_quantity'),
    path('decrease/<int:id>/', views.decrease_quantity, name='decrease_quantity'),

    path('remove/<int:id>/', views.remove_item, name='remove_item'),

    path('checkout/', views.checkout, name='checkout'),

]