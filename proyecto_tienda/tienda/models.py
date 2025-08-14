from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from decimal import Decimal

class Material(models.Model):
    """Modelo para los materiales disponibles en la tienda"""
    nombre = models.CharField(max_length=200, verbose_name="Nombre del material")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")
    precio = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    stock = models.PositiveIntegerField(default=0, verbose_name="Stock disponible")
    imagen = models.ImageField(upload_to='materiales/', blank=True, null=True, verbose_name="Imagen")
    activo = models.BooleanField(default=True, verbose_name="Disponible")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    
    class Meta:
        verbose_name = "Material"
        verbose_name_plural = "Materiales"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} - ${self.precio}"

class Carrito(models.Model):
    """Modelo para el carrito de compras del usuario"""
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Usuario")
    material = models.ForeignKey(Material, on_delete=models.CASCADE, verbose_name="Material")
    cantidad = models.PositiveIntegerField(default=1, verbose_name="Cantidad")
    fecha_agregado = models.DateTimeField(auto_now_add=True, verbose_name="Fecha agregado")
    
    class Meta:
        verbose_name = "Carrito"
        verbose_name_plural = "Carritos"
        unique_together = ['usuario', 'material']
    
    def __str__(self):
        return f"{self.usuario.username} - {self.material.nombre} x{self.cantidad}"
    
    @property
    def subtotal(self):
        return self.material.precio * self.cantidad

class Pedido(models.Model):
    """Modelo para los pedidos realizados por los usuarios"""
    ESTADOS_PEDIDO = [
        ('pendiente', 'Pendiente'),
        ('en_proceso', 'En Proceso'),
        ('listo', 'Listo para Retirar'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado'),
    ]
    
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Usuario")
    fecha_pedido = models.DateTimeField(auto_now_add=True, verbose_name="Fecha del pedido")
    estado = models.CharField(max_length=20, choices=ESTADOS_PEDIDO, default='pendiente', verbose_name="Estado")
    total = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Total")
    observaciones = models.TextField(blank=True, verbose_name="Observaciones")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Última actualización")
    
    class Meta:
        verbose_name = "Pedido"
        verbose_name_plural = "Pedidos"
        ordering = ['-fecha_pedido']
    
    def __str__(self):
        return f"Pedido #{self.id} - {self.usuario.username} - {self.get_estado_display()}"

class ItemPedido(models.Model):
    """Modelo para los items individuales de cada pedido"""
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='items', verbose_name="Pedido")
    material = models.ForeignKey(Material, on_delete=models.CASCADE, verbose_name="Material")
    cantidad = models.PositiveIntegerField(verbose_name="Cantidad")
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio unitario")
    
    class Meta:
        verbose_name = "Item de Pedido"
        verbose_name_plural = "Items de Pedido"
    
    def __str__(self):
        return f"{self.material.nombre} x{self.cantidad} - ${self.precio_unitario}"
    
    @property
    def subtotal(self):
        return self.precio_unitario * self.cantidad

class Notificacion(models.Model):
    """Modelo para las notificaciones del sistema"""
    TIPOS_NOTIFICACION = [
        ('nuevo_pedido', 'Nuevo Pedido'),
        ('pedido_listo', 'Pedido Listo'),
        ('pedido_cancelado', 'Pedido Cancelado'),
        ('stock_bajo', 'Stock Bajo'),
    ]
    
    tipo = models.CharField(max_length=20, choices=TIPOS_NOTIFICACION, verbose_name="Tipo")
    titulo = models.CharField(max_length=200, verbose_name="Título")
    mensaje = models.TextField(verbose_name="Mensaje")
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Usuario")
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Pedido")
    leida = models.BooleanField(default=False, verbose_name="Leída")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    
    class Meta:
        verbose_name = "Notificación"
        verbose_name_plural = "Notificaciones"
        ordering = ['-fecha_creacion']
    
    def __str__(self):
        return f"{self.get_tipo_display()} - {self.titulo}"
