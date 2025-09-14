from django.db import models
from django.conf import settings
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='children')
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Categories'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products')
    stock = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.name

    @property
    def size_options(self):
        slug = (self.category.slug or '').lower()
        name = (self.name or '').lower()

        # Clothing keywords (shirts / t-shirts)
        clothing_slugs = {"fashion", "shirt", "t-shirt", "tshirt", "clothing", "apparel", "tops"}
        clothing_names = {"shirt", "t-shirt", "tshirt", "tee"}

        # Footwear keywords (shoes / slippers / slides etc.)
        shoe_slugs = {"shoe", "shoes", "footwear", "foot-ware", "foot ware", "slipper", "slippers", "sandal", "sandals", "flipflop", "flip-flop", "slides", "slide", "sneakers", "sneaker", "trainer", "trainers"}
        shoe_names = {"shoe", "shoes", "slipper", "slippers", "sandal", "sandals", "flipflop", "flip-flop", "slides", "slide", "sneakers", "sneaker", "trainer", "trainers", "benassi"}

        if slug in clothing_slugs or any(k in name for k in clothing_names):
            return ["S", "M", "L", "XL"]
        if slug in shoe_slugs or any(k in name for k in shoe_names):
            return ["7", "8", "9", "10"]
        return []

    @property
    def requires_size(self) -> bool:
        return len(self.size_options) > 0


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/')

    def __str__(self) -> str:
        return f"Image of {self.product.name}"


class Like(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')

    def __str__(self) -> str:
        return f"{self.user} likes {self.product}"


class Wishlist(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='wishlist')
    products = models.ManyToManyField(Product, blank=True, related_name='wishlisted_by')

    def __str__(self) -> str:
        return f"Wishlist of {self.user}"

# Create your models here.
