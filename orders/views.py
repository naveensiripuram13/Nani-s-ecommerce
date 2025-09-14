from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Order, OrderItem, Address
from cart.models import Cart, CartItem


@login_required
def checkout_view(request):
    cart = getattr(request.user, 'cart', None)
    if not cart or cart.items.count() == 0:
        messages.error(request, 'Your cart is empty')
        return redirect('cart:view')

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        line1 = request.POST.get('line1')
        line2 = request.POST.get('line2')
        city = request.POST.get('city')
        state = request.POST.get('state')
        zip_code = request.POST.get('zip_code')
        phone = request.POST.get('phone')

        address = Address.objects.create(
            user=request.user, name=name, phone=phone, line1=line1, line2=line2 or '', city=city, state=state, zip_code=zip_code
        )

        # Validate stock and compute total
        total = 0
        for item in cart.items.select_related('product'):
            if item.product.stock < item.quantity:
                messages.error(request, f'Not enough stock for {item.product.name}')
                return redirect('cart:view')
            total += item.subtotal

        # Since there is no payment gateway here, mark as PAID (Success) on placement
        order = Order.objects.create(user=request.user, address=address, total=total, status=Order.STATUS_PAID)
        for item in cart.items.select_related('product'):
            OrderItem.objects.create(order=order, product=item.product, quantity=item.quantity, unit_price=item.unit_price)
            # decrement stock
            item.product.stock -= item.quantity
            item.product.save()

        cart.items.all().delete()
        return redirect('orders:success', order_id=order.id)

    return render(request, 'orders/checkout.html', {"cart": cart})


@login_required
def order_success_view(request, order_id):
    # Allow staff to view any order by ID. For normal users, show only their orders
    order = get_object_or_404(Order, id=order_id)
    if not request.user.is_staff and order.user_id != request.user.id:
        messages.error(request, 'You are not allowed to view this order.')
        return redirect('accounts:profile')
    return render(request, 'orders/success.html', {"order": order})

# Create your views here.
