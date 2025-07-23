from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Product, Order
from .forms import ProductForm, OrderForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
import re



@login_required(login_url='user-login')
def index(request):
    products = Product.objects.all()
    product_count = products.count()
    orders = Order.objects.all()
    order_count = orders.count()
    staff = User.objects.filter(is_staff=True)
    staff_count = staff.count()

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.customer = request.user
            obj.save()
            messages.success(request, 'Order created successfully.')
            return redirect('dashboard-index')
    else:
        form = OrderForm()
    product_quantities = [int(re.search(r'\d+', p.quantity or '0').group(0)) if re.search(r'\d+', p.quantity or '0') else 0 for p in products]
    order_quantities = [o.order_quantity or 0 for o in orders]
    # Convert QuerySet to list for JSON serialization
    product_labels = list(products.values_list('name', flat=True))
    order_labels = list(orders.values_list('name__name', flat=True))
    # Debug output
    print("Product Labels:", product_labels)
    print("Product Quantities:", product_quantities)
    print("Order Labels:", order_labels)
    print("Order Quantities:", order_quantities)
    context = {
        'form': form,
        'orders': orders,
        'products': products,
        'product_count': product_count,
        'order_count': order_count,
        'staff_count': staff_count,
        'product_quantities': product_quantities,
        'order_quantities': order_quantities,
        'product_labels': product_labels,
        'order_labels': order_labels,
    }
    return render(request, 'dashboard/index.html', context)

@login_required(login_url='user-login')
def products(request):
    products = Product.objects.all()
    product_count = products.count()
    staff = User.objects.filter(is_staff=True)
    staff_count = staff.count()
    orders = Order.objects.all()
    order_count = orders.count()
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            product_name = form.cleaned_data.get('name')
            messages.success(request, f'{product_name} has been added')
            return redirect('dashboard-products')
    else:
        form = ProductForm()
    context = {
        'products': products,
        'form': form,
        'staff_count': staff_count,
        'product_count': product_count,
        'order_count': order_count,
        'product_data': list(zip(products, [p.quantity or '0' for p in products])),
    }
    return render(request, 'dashboard/products.html', context)

@login_required(login_url='user-login')
def product_detail(request, pk):
    product = Product.objects.get(id=pk)
    products = Product.objects.all()
    product_count = products.count()
    orders = Order.objects.all()
    order_count = orders.count()
    staff = User.objects.filter(is_staff=True)
    staff_count = staff.count()
    context = {
        'product': product,
        'product_count': product_count,
        'order_count': order_count,
        'staff_count': staff_count,
        'quantity_numeric': int(re.search(r'\d+', product.quantity or '0').group(0)) if re.search(r'\d+', product.quantity or '0') else 0,
    }
    return render(request, 'dashboard/products_detail.html', context)

@login_required(login_url='user-login')
def customers(request):
    customers = User.objects.exclude(is_superuser=True)
    customer_count = customers.count()
    products = Product.objects.all()
    product_count = products.count()
    orders = Order.objects.all()
    order_count = orders.count()
    staff = User.objects.filter(is_staff=True)
    staff_count = staff.count()
    context = {
        'customers': customers,
        'customer_count': customer_count,
        'product_count': product_count,
        'order_count': order_count,
        'staff_count': staff_count,
    }
    return render(request, 'dashboard/customers.html', context)

@login_required(login_url='user-login')
def customer_detail(request, pk):
    customer = User.objects.get(id=pk)
    profile = customer.profile if hasattr(customer, 'profile') else None
    staff = User.objects.filter(is_staff=True)
    staff_count = staff.count()
    products = Product.objects.all()
    product_count = products.count()
    orders = Order.objects.all()
    order_count = orders.count()
    context = {
        'customer': customer,
        'profile': profile,
        'staff_count': staff_count,
        'product_count': product_count,
        'order_count': order_count,
    }
    return render(request, 'dashboard/customers_detail.html', context)

@login_required(login_url='user-login')
def product_edit(request, pk):
    item = Product.objects.get(id=pk)
    products = Product.objects.all()
    product_count = products.count()
    orders = Order.objects.all()
    order_count = orders.count()
    staff = User.objects.filter(is_staff=True)
    staff_count = staff.count()
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, f'{item.name} has been updated')
            return redirect('dashboard-products')
    else:
        form = ProductForm(instance=item)
    context = {
        'form': form,
        'product_count': product_count,
        'order_count': order_count,
        'staff_count': staff_count,
    }
    return render(request, 'dashboard/products_edit.html', context)

@login_required(login_url='user-login')
def product_delete(request, pk):
    item = Product.objects.get(id=pk)
    products = Product.objects.all()
    product_count = products.count()
    orders = Order.objects.all()
    order_count = orders.count()
    staff = User.objects.filter(is_staff=True)
    staff_count = staff.count()
    if request.method == 'POST':
        item.delete()
        messages.success(request, f'{item.name} has been deleted')
        return redirect('dashboard-products')
    context = {
        'item': item,
        'product_count': product_count,
        'order_count': order_count,
        'staff_count': staff_count,
    }
    return render(request, 'dashboard/products_delete.html', context)

@login_required(login_url='user-login')
def order(request):
    orders = Order.objects.all()
    order_count = orders.count()
    staff = User.objects.filter(is_staff=True)
    staff_count = staff.count()
    products = Product.objects.all()
    product_count = products.count()
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.customer = request.user
            obj.save()
            messages.success(request, 'Order created successfully.')
            return redirect('dashboard-order')
    else:
        form = OrderForm()
    context = {
        'orders': orders,
        'form': form,
        'staff_count': staff_count,
        'product_count': product_count,
        'order_count': order_count,
        'product_quantities': [int(re.search(r'\d+', p.quantity or '0').group(0)) if re.search(r'\d+', p.quantity or '0') else 0 for p in products],
    }
    return render(request, 'dashboard/order.html', context)