from django.contrib import admin
from django.utils.html import format_html
from .models import Material, Carrito, Pedido, ItemPedido, Notificacion

@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'stock', 'activo', 'fecha_creacion']
    list_filter = ['activo', 'fecha_creacion']
    search_fields = ['nombre', 'descripcion']
    list_editable = ['precio', 'stock', 'activo']
    readonly_fields = ['fecha_creacion']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('nombre', 'descripcion', 'precio', 'stock')
        }),
        ('Imagen', {
            'fields': ('imagen',)
        }),
        ('Estado', {
            'fields': ('activo', 'fecha_creacion')
        }),
    )

@admin.register(Carrito)
class CarritoAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'material', 'cantidad', 'subtotal', 'fecha_agregado']
    list_filter = ['fecha_agregado']
    search_fields = ['usuario__username', 'material__nombre']
    readonly_fields = ['fecha_agregado']

class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 0
    readonly_fields = ['subtotal']

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ['id', 'usuario', 'estado', 'total', 'fecha_pedido', 'fecha_actualizacion']
    list_filter = ['estado', 'fecha_pedido', 'fecha_actualizacion']
    search_fields = ['usuario__username', 'id']
    readonly_fields = ['fecha_pedido', 'fecha_actualizacion']
    inlines = [ItemPedidoInline]
    
    fieldsets = (
        ('Información del Pedido', {
            'fields': ('usuario', 'estado', 'total')
        }),
        ('Detalles', {
            'fields': ('observaciones', 'fecha_pedido', 'fecha_actualizacion')
        }),
    )
    
    def save_model(self, request, obj, form, change):
        # Crear notificación cuando el estado cambia a "listo"
        if change:
            old_obj = Pedido.objects.get(pk=obj.pk)
            if old_obj.estado != obj.estado and obj.estado == 'listo':
                Notificacion.objects.create(
                    tipo='pedido_listo',
                    titulo=f'Pedido #{obj.id} Listo',
                    mensaje=f'Tu pedido #{obj.id} está listo para retirar.',
                    usuario=obj.usuario,
                    pedido=obj
                )
        super().save_model(request, obj, form, change)

@admin.register(ItemPedido)
class ItemPedidoAdmin(admin.ModelAdmin):
    list_display = ['pedido', 'material', 'cantidad', 'precio_unitario', 'subtotal']
    list_filter = ['pedido__estado']
    search_fields = ['pedido__id', 'material__nombre']
    readonly_fields = ['subtotal']

@admin.register(Notificacion)
class NotificacionAdmin(admin.ModelAdmin):
    list_display = ['tipo', 'titulo', 'usuario', 'leida', 'fecha_creacion']
    list_filter = ['tipo', 'leida', 'fecha_creacion']
    search_fields = ['titulo', 'mensaje', 'usuario__username']
    readonly_fields = ['fecha_creacion']
    list_editable = ['leida']
    
    def mark_as_read(self, request, queryset):
        queryset.update(leida=True)
    mark_as_read.short_description = "Marcar como leídas"
    
    actions = ['mark_as_read']
