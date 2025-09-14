from django.db import models
from catalog.models import Wishlist
from cart.models import Cart


def wishlist_count(request):
    if not request.user.is_authenticated:
        return {"wishlist_count": 0}
    wishlist = Wishlist.objects.filter(user=request.user).first()
    count = wishlist.products.count() if wishlist else 0
    return {"wishlist_count": count}

def cart_count(request):
    if not request.user.is_authenticated:
        return {"cart_count": 0}
    cart = Cart.objects.filter(user=request.user).first()
    count = cart.items.aggregate(total=models.Sum('quantity'))['total'] if cart else 0
    return {"cart_count": count or 0}


