from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product, Cart, Order


# ================= HOME PAGE =================

def home(request):

    query = request.GET.get('search')

    if query:

        products = Product.objects.filter(
            name__icontains=query
        )

    else:

        products = Product.objects.all()

    cart_count = 0

    if request.user.is_authenticated:

        cart_count = Cart.objects.filter(
            user=request.user
        ).count()

    return render(request, 'store/home.html', {

        'products': products,
        'cart_count': cart_count

    })


# ================= ADD TO CART =================

@login_required
def add_to_cart(request, product_id):

    product = Product.objects.get(id=product_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:

        cart_item.quantity += 1

        cart_item.save()

    return redirect('cart')


# ================= CART PAGE =================

@login_required
def cart(request):

    cart_items = Cart.objects.filter(
        user=request.user
    )

    total = 0

    for item in cart_items:

        total += item.product.price * item.quantity

    return render(request, 'store/cart.html', {

        'cart_items': cart_items,
        'total': total

    })


# ================= REMOVE FROM CART =================

@login_required
def remove_from_cart(request, cart_id):

    item = Cart.objects.get(id=cart_id)

    item.delete()

    return redirect('cart')


# ================= PRODUCT DETAIL =================

def product_detail(request, id):

    product = get_object_or_404(
        Product,
        id=id
    )

    return render(request, 'store/product_detail.html', {

        'product': product

    })


# ================= PLACE ORDER =================

@login_required
def place_order(request):

    cart_items = Cart.objects.filter(
        user=request.user
    )

    if not cart_items:

        return redirect('cart')

    for item in cart_items:

        Order.objects.create(

            user=request.user,
            product=item.product,
            quantity=item.quantity,
            total_price=item.product.price * item.quantity

        )

    cart_items.delete()

    return redirect('order_success')


# ================= ORDER SUCCESS =================

def order_success(request):

    return render(
        request,
        'store/order_success.html'
    )
    
def products(request):
    return render(request, 'store/products.html')