from django.urls import path
from . import views

app_name = 'tienda'

urlpatterns = [
    # Páginas principales
    path('', views.home, name='home'),
    path('perfil/', views.perfil, name='perfil'),
    
    # Autenticación
    path('registro/', views.registro, name='registro'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Carrito
    path('carrito/', views.carrito, name='carrito'),
    path('agregar-al-carrito/', views.agregar_al_carrito, name='agregar_al_carrito'),
    path('actualizar-carrito/', views.actualizar_carrito, name='actualizar_carrito'),
    path('remover-del-carrito/', views.remover_del_carrito, name='remover_del_carrito'),
    path('realizar-pedido/', views.realizar_pedido, name='realizar_pedido'),
    
    # Pedidos
    path('mis-pedidos/', views.mis_pedidos, name='mis_pedidos'),
    path('pedido/<int:pedido_id>/', views.detalle_pedido, name='detalle_pedido'),
    
    # Notificaciones
    path('notificaciones/', views.notificaciones, name='notificaciones'),
    
    # API endpoints
    path('api/carrito-count/', views.api_carrito_count, name='api_carrito_count'),
    path('api/notificaciones-count/', views.api_notificaciones_count, name='api_notificaciones_count'),
    path('api/actualizar-carrito-ajax/', views.api_actualizar_carrito_ajax, name='api_actualizar_carrito_ajax'),
] 