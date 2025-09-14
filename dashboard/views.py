from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count, Sum
from django.contrib.auth import get_user_model
from orders.models import Order, OrderItem
from catalog.models import Product, Category, Like
from django.shortcuts import get_object_or_404


User = get_user_model()


@staff_member_required
def index(request):
    users_count = User.objects.count()
    orders_count = Order.objects.count()
    orders_per_user = User.objects.annotate(cnt=Count('orders')).order_by('-cnt')[:10]
    total_items_sold = OrderItem.objects.aggregate(total=Sum('quantity'))['total'] or 0
    top_products = (
        OrderItem.objects.values('product__name').annotate(qty=Sum('quantity')).order_by('-qty')[:5]
    )
    liked_records = Like.objects.select_related('user', 'product').order_by('-created_at')[:20]

    context = {
        'users_count': users_count,
        'orders_count': orders_count,
        'orders_per_user': orders_per_user,
        'total_items_sold': total_items_sold,
        'top_products': top_products,
        'liked_records': liked_records,
    }
    return render(request, 'dashboard/index.html', context)

@staff_member_required
def users_list(request):
    users = User.objects.annotate(orders_count=Count('orders')).order_by('-orders_count')
    return render(request, 'dashboard/users.html', {"users": users})

@staff_member_required
def orders_list(request):
    orders = Order.objects.select_related('user').order_by('-created_at')
    return render(request, 'dashboard/orders.html', {"orders": orders})

@staff_member_required
def items_sold(request):
    items = OrderItem.objects.select_related('order', 'product').order_by('-order__created_at')
    return render(request, 'dashboard/items.html', {"items": items})

@staff_member_required
def user_orders(request, user_id):
    user = get_object_or_404(User, id=user_id)
    orders = user.orders.prefetch_related('items', 'items__product').order_by('-created_at')
    return render(request, 'dashboard/user_orders.html', {"selected_user": user, "orders": orders})

