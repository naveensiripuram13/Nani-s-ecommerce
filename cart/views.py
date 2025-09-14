from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Cart, CartItem
from catalog.models import Product


def _get_or_create_cart(user):
    cart, _ = Cart.objects.get_or_create(user=user)
    return cart


@login_required
def view_cart(request):
    cart = _get_or_create_cart(request.user)
    return render(request, 'cart/cart.html', {"cart": cart})


@login_required
def add_to_cart(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    if product.stock <= 0:
        messages.error(request, 'Product out of stock')
        return redirect('catalog:product_detail', slug=slug)
    selected_size = request.POST.get('size', '').strip()
    if product.requires_size and not selected_size:
        messages.error(request, 'Please select a size')
        return redirect('catalog:product_detail', slug=slug)
    if product.requires_size and selected_size not in product.size_options:
        messages.error(request, 'Invalid size selection')
        return redirect('catalog:product_detail', slug=slug)
    cart = _get_or_create_cart(request.user)
    item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        size=selected_size,
        defaults={"unit_price": product.price},
    )
    if not created:
        if product.stock < item.quantity + 1:
            messages.error(request, 'Not enough stock')
            return redirect('catalog:product_detail', slug=slug)
        item.quantity += 1
        item.save()
    messages.success(request, 'Added to cart')
    return redirect('cart:view')


@login_required
def update_quantity(request, item_id):
    cart = _get_or_create_cart(request.user)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    qty = int(request.POST.get('quantity', '1'))
    if qty <= 0:
        item.delete()
    else:
        if item.product.stock < qty:
            messages.error(request, 'Not enough stock')
        else:
            item.quantity = qty
            item.save()
    return redirect('cart:view')


@login_required
def remove_item(request, item_id):
    cart = _get_or_create_cart(request.user)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    item.delete()
    return redirect('cart:view')


@login_required
def clear_cart(request):
    cart = _get_or_create_cart(request.user)
    cart.items.all().delete()
    return redirect('cart:view')

# Create your views here.
