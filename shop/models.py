from django.db import models
from django.urls import reverse
from django.utils.translation import gettext as _

class Category(models.Model):
    name = models.CharField(_('name'),max_length=200)
    slug = models.CharField(max_length=200, unique=True)

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self):
        return reverse("shop:product_list_with_category",args=[self.slug])

    class Meta:
        ordering = ["name"]
        indexes = [models.Index(fields=["name"])]
        verbose_name = "category"
        verbose_name_plural = "categories"



class Product(models.Model):
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="products"
    )
    name = models.CharField(_('name'),max_length=200)
    slug = models.CharField(max_length=200)
    image = models.ImageField(blank=True, upload_to="products")
    description = models.TextField(_('description'))
    price = models.DecimalField(_('price'),max_digits=10, decimal_places=2)
    available = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        indexes = [
            models.Index(fields=["name"]),
            models.Index(fields=["id", "slug"]),
            models.Index(fields=["-created"]),
        ]

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self):
        return reverse("shop:product_detail",args=[self.id,self.slug])