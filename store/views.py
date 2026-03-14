from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order, OrderItem
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages


@login_required
def home(request):

    query = request.GET.get('q')

    if query:
        products = Product.objects.filter(name__icontains=query)
    else:
        products = Product.objects.all()

    return render(request,'store/home.html',{'products':products})



def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'store/product_detail.html', {'product': product})


@login_required
def cart(request):
    order, created = Order.objects.get_or_create(user=request.user, completed=False)
    items = OrderItem.objects.filter(order=order)

    total = sum([item.get_total() for item in items])

    return render(request, 'store/cart.html', {'items': items, 'total': total})


@login_required
def add_to_cart(request, id):
    product = Product.objects.get(id=id)

    order, created = Order.objects.get_or_create(user=request.user, completed=False)

    item, created = OrderItem.objects.get_or_create(order=order, product=product)

    if not created:
        item.quantity += 1
        item.save()

    return redirect('cart')


@login_required
def increase_quantity(request, id):
    item = get_object_or_404(OrderItem, id=id)
    item.quantity += 1
    item.save()
    return redirect('cart')


@login_required
def decrease_quantity(request, id):
    item = get_object_or_404(OrderItem, id=id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart')


@login_required
def remove_item(request, id):
    item = get_object_or_404(OrderItem, id=id)
    item.delete()
    return redirect('cart')


@login_required
def checkout(request):
    order = Order.objects.get(user=request.user, completed=False)
    order.completed = True
    order.save()

    return render(request, 'store/order_success.html')


def register(request):

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = User.objects.create_user(username=username, password=password)
        user.save()

        return redirect('login')

    return render(request, 'store/register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')

    return render(request, 'store/login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        user.save()
        return redirect('login')

    return render(request, "register.html")