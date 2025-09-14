from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Product, Category, Like, Wishlist


@login_required
def shop_view(request):
    query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category')
    

    products = Product.objects.filter(is_active=True)
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))
    if category_slug:
        products = products.filter(category__slug=category_slug)
    

    paginator = Paginator(products.order_by('-created_at'), 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.filter(is_active=True)
    wishlist_ids = set()
    if request.user.is_authenticated:
        wishlist = Wishlist.objects.filter(user=request.user).first()
        if wishlist:
            wishlist_ids = set(wishlist.products.values_list('id', flat=True))
    return render(
        request,
        'catalog/shop.html',
        {
            "page_obj": page_obj,
            "products": page_obj.object_list,
            "categories": categories,
            "query": query,
            "wishlist_ids": wishlist_ids,
        },
    )


def product_detail_view(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    liked = False
    in_wishlist = False
    if request.user.is_authenticated:
        liked = Like.objects.filter(user=request.user, product=product).exists()
        wishlist = Wishlist.objects.filter(user=request.user).first()
        if wishlist:
            in_wishlist = wishlist.products.filter(pk=product.pk).exists()
    return render(request, 'catalog/product_detail.html', {"product": product, "liked": liked, "in_wishlist": in_wishlist})


@login_required
def toggle_like_view(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    like, created = Like.objects.get_or_create(user=request.user, product=product)
    if not created:
        like.delete()
    return redirect('catalog:product_detail', slug=slug)


@login_required
def wishlist_view(request):
    wishlist, _ = Wishlist.objects.get_or_create(user=request.user)
    return render(request, 'catalog/wishlist.html', {"wishlist": wishlist})


@login_required
def add_to_wishlist_view(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    wishlist, _ = Wishlist.objects.get_or_create(user=request.user)
    wishlist.products.add(product)
    return redirect('catalog:wishlist')


@login_required
def remove_from_wishlist_view(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    wishlist, _ = Wishlist.objects.get_or_create(user=request.user)
    wishlist.products.remove(product)
    return redirect('catalog:wishlist')

# Create your views here.
