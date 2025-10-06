from django.db import models

class Category(models.Model):
    name = models.CharField("Nombre", max_length=100)
    slug = models.SlugField("Identificador", unique=True)
    def __str__(self): return self.name
    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"

class Size(models.Model):
    name = models.CharField("Nombre", max_length=50, unique=True)
    slug = models.SlugField("Identificador", unique=True)
    def __str__(self): return self.name
    class Meta:
        verbose_name = "Talle"
        verbose_name_plural = "Talles"

class Color(models.Model):
    name = models.CharField("Nombre", max_length=50, unique=True)
    slug = models.SlugField("Identificador", unique=True)
    hex = models.CharField("Código HEX", max_length=7, blank=True, help_text="#RRGGBB (opcional)")
    def __str__(self): return self.name
    class Meta:
        verbose_name = "Color"
        verbose_name_plural = "Colores"

class Product(models.Model):
    category = models.ForeignKey(Category, verbose_name="Categoría", on_delete=models.CASCADE, related_name='products')
    name = models.CharField("Nombre", max_length=200)
    description = models.TextField("Descripción", blank=True)
    price = models.DecimalField("Precio", max_digits=12, decimal_places=2)
    is_active = models.BooleanField("Activo", default=True)
    sizes = models.ManyToManyField(Size, verbose_name="Talles", blank=True, related_name="products")
    colors = models.ManyToManyField(Color, verbose_name="Colores", blank=True, related_name="products")

    def __str__(self): 
        return self.name

    def main_image_url(self):
        """
        Devuelve la URL de la primera imagen (o None si no tiene).
        Útil para listados.
        """
        first = self.images.order_by('order', 'id').first()
        return first.image.url if first and first.image else None

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"

class ProductImage(models.Model):
    """
    Galería de imágenes por producto (N imágenes por producto).
    """
    product = models.ForeignKey(Product, verbose_name="Producto", related_name='images', on_delete=models.CASCADE)
    image = models.ImageField("Imagen", upload_to='products/%Y/%m/%d/')
    is_main = models.BooleanField("Principal", default=False)
    order = models.PositiveIntegerField("Orden", default=0)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = "Imagen de producto"
        verbose_name_plural = "Imágenes de producto"

    def __str__(self):
        return f"Imagen de {self.product.name} ({self.id})"
