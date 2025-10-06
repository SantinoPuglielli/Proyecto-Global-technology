from django.db import models
from django.contrib.auth import get_user_model

class Order(models.Model):
    STATUS = [
        ('created','Creada'),('approved','Aprobada'),
        ('pending','Pendiente'),('rejected','Rechazada'),('cancelled','Cancelada')
    ]
    user = models.ForeignKey(get_user_model(), verbose_name="Usuario", null=True, blank=True, on_delete=models.SET_NULL)
    total_amount = models.DecimalField("Monto total", max_digits=12, decimal_places=2, default=0)
    mp_preference_id = models.CharField("ID de preferencia MP", max_length=120, blank=True)
    mp_payment_id = models.CharField("ID de pago MP", max_length=120, blank=True)
    status = models.CharField("Estado", max_length=20, choices=STATUS, default='created')
    created_at = models.DateTimeField("Fecha de creación", auto_now_add=True)
    def __str__(self):
        return f"Order #{self.id} - {self.status}"

    class Meta:
        verbose_name = "Pedido"
        verbose_name_plural = "Pedidos"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, verbose_name="Pedido", related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey('catalog.Product', verbose_name="Producto", on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField("Cantidad", default=1)
    unit_price = models.DecimalField("Precio unitario", max_digits=12, decimal_places=2)
    
    class Meta:
        verbose_name = "Ítem de pedido"
        verbose_name_plural = "Ítems de pedido"
