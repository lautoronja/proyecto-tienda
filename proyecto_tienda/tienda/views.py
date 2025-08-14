from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Sum, Q
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from decimal import Decimal
import json

from .models import Material, Carrito, Pedido, ItemPedido, Notificacion

def home(request):
    """Vista principal - lista de materiales"""
    materiales = Material.objects.filter(activo=True).order_by('nombre')
    context = {
        'materiales': materiales,
    }
    return render(request, 'tienda/home.html', context)

def registro(request):
    """Vista para registro de usuarios"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '¡Registro exitoso! Bienvenido.')
            return redirect('home')
    else:
        form = UserCreationForm()
    
    return render(request, 'tienda/registro.html', {'form': form})

def login_view(request):
    """Vista para inicio de sesión"""
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'¡Bienvenido, {username}!')
                return redirect('home')
    else:
        form = AuthenticationForm()
    
    return render(request, 'tienda/login.html', {'form': form})

@login_required
def logout_view(request):
    """Vista para cerrar sesión"""
    logout(request)
    messages.info(request, 'Has cerrado sesión.')
    return redirect('home')

@login_required
def carrito(request):
    """Vista del carrito de compras"""
    items_carrito = Carrito.objects.filter(usuario=request.user)
    total = sum(item.subtotal for item in items_carrito)
    
    context = {
        'items_carrito': items_carrito,
        'total': total,
    }
    return render(request, 'tienda/carrito.html', context)

@login_required
@require_POST
def agregar_al_carrito(request):
    """Agregar material al carrito"""
    material_id = request.POST.get('material_id')
    cantidad = int(request.POST.get('cantidad', 1))
    
    material = get_object_or_404(Material, id=material_id, activo=True)
    
    # Verificar stock
    if material.stock < cantidad:
        messages.error(request, f'No hay suficiente stock de {material.nombre}')
        return redirect('home')
    
    # Agregar o actualizar carrito
    carrito_item, created = Carrito.objects.get_or_create(
        usuario=request.user,
        material=material,
        defaults={'cantidad': cantidad}
    )
    
    if not created:
        carrito_item.cantidad += cantidad
        carrito_item.save()
    
    messages.success(request, f'{material.nombre} agregado al carrito')
    return redirect('carrito')

@login_required
@require_POST
def actualizar_carrito(request):
    """Actualizar cantidad en el carrito"""
    carrito_id = request.POST.get('carrito_id')
    cantidad = int(request.POST.get('cantidad', 1))
    
    carrito_item = get_object_or_404(Carrito, id=carrito_id, usuario=request.user)
    
    if cantidad <= 0:
        carrito_item.delete()
        messages.info(request, 'Item removido del carrito')
    else:
        # Verificar stock
        if carrito_item.material.stock < cantidad:
            messages.error(request, f'No hay suficiente stock de {carrito_item.material.nombre}')
            return redirect('carrito')
        
        carrito_item.cantidad = cantidad
        carrito_item.save()
        messages.success(request, 'Carrito actualizado')
    
    return redirect('carrito')

@login_required
@require_POST
def remover_del_carrito(request):
    """Remover item del carrito"""
    carrito_id = request.POST.get('carrito_id')
    carrito_item = get_object_or_404(Carrito, id=carrito_id, usuario=request.user)
    material_nombre = carrito_item.material.nombre
    carrito_item.delete()
    
    messages.success(request, f'{material_nombre} removido del carrito')
    return redirect('carrito')

@login_required
def realizar_pedido(request):
    """Realizar pedido desde el carrito"""
    items_carrito = Carrito.objects.filter(usuario=request.user)
    
    if not items_carrito.exists():
        messages.error(request, 'Tu carrito está vacío')
        return redirect('carrito')
    
    # Verificar stock de todos los items
    for item in items_carrito:
        if item.material.stock < item.cantidad:
            messages.error(request, f'No hay suficiente stock de {item.material.nombre}')
            return redirect('carrito')
    
    # Calcular total
    total = sum(item.subtotal for item in items_carrito)
    
    # Crear pedido
    pedido = Pedido.objects.create(
        usuario=request.user,
        total=total
    )
    
    # Crear items del pedido
    for item_carrito in items_carrito:
        ItemPedido.objects.create(
            pedido=pedido,
            material=item_carrito.material,
            cantidad=item_carrito.cantidad,
            precio_unitario=item_carrito.material.precio
        )
        
        # Actualizar stock
        item_carrito.material.stock -= item_carrito.cantidad
        item_carrito.material.save()
    
    # Limpiar carrito
    items_carrito.delete()
    
    # Crear notificación para admin
    Notificacion.objects.create(
        tipo='nuevo_pedido',
        titulo=f'Nuevo Pedido #{pedido.id}',
        mensaje=f'El usuario {request.user.username} ha realizado un pedido por ${total}',
        pedido=pedido
    )
    
    messages.success(request, f'¡Pedido realizado exitosamente! Número de pedido: #{pedido.id}')
    return redirect('mis_pedidos')

@login_required
def mis_pedidos(request):
    """Vista de pedidos del usuario"""
    pedidos = Pedido.objects.filter(usuario=request.user).order_by('-fecha_pedido')
    
    context = {
        'pedidos': pedidos,
    }
    return render(request, 'tienda/mis_pedidos.html', context)

@login_required
def detalle_pedido(request, pedido_id):
    """Vista detallada de un pedido"""
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    
    context = {
        'pedido': pedido,
    }
    return render(request, 'tienda/detalle_pedido.html', context)

@login_required
def notificaciones(request):
    """Vista de notificaciones del usuario"""
    notificaciones = Notificacion.objects.filter(usuario=request.user).order_by('-fecha_creacion')
    
    # Marcar como leídas
    notificaciones.update(leida=True)
    
    context = {
        'notificaciones': notificaciones,
    }
    return render(request, 'tienda/notificaciones.html', context)

@login_required
def perfil(request):
    """Vista del perfil del usuario"""
    context = {
        'user': request.user,
    }
    return render(request, 'tienda/perfil.html', context)

# API endpoints para AJAX
@login_required
def api_carrito_count(request):
    """API para obtener cantidad de items en carrito"""
    count = Carrito.objects.filter(usuario=request.user).count()
    return JsonResponse({'count': count})

@login_required
def api_notificaciones_count(request):
    """API para obtener cantidad de notificaciones no leídas"""
    count = Notificacion.objects.filter(usuario=request.user, leida=False).count()
    return JsonResponse({'count': count})

@csrf_exempt
@login_required
def api_actualizar_carrito_ajax(request):
    """API para actualizar carrito via AJAX"""
    if request.method == 'POST':
        data = json.loads(request.body)
        carrito_id = data.get('carrito_id')
        cantidad = int(data.get('cantidad', 1))
        
        try:
            carrito_item = Carrito.objects.get(id=carrito_id, usuario=request.user)
            
            if cantidad <= 0:
                carrito_item.delete()
                return JsonResponse({'success': True, 'message': 'Item removido'})
            
            if carrito_item.material.stock < cantidad:
                return JsonResponse({
                    'success': False, 
                    'message': f'No hay suficiente stock de {carrito_item.material.nombre}'
                })
            
            carrito_item.cantidad = cantidad
            carrito_item.save()
            
            return JsonResponse({
                'success': True, 
                'message': 'Carrito actualizado',
                'subtotal': float(carrito_item.subtotal)
            })
            
        except Carrito.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Item no encontrado'})
    
    return JsonResponse({'success': False, 'message': 'Método no permitido'})
