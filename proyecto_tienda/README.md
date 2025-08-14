# Sistema de Tienda de Materiales - Django

Un sistema completo de backend para una tienda de materiales de construcción con funcionalidades de carrito de compras, pedidos y notificaciones.

## 🚀 Características

- **Autenticación de usuarios**: Registro e inicio de sesión
- **Catálogo de materiales**: Lista de productos con precios y stock
- **Carrito de compras**: Agregar, actualizar y remover items
- **Sistema de pedidos**: Crear pedidos desde el carrito
- **Notificaciones**: Sistema de alertas para usuarios y administradores
- **Panel de administración**: Gestión completa de materiales, pedidos y usuarios
- **Interfaz moderna**: Diseño responsive con Bootstrap 5

## 📋 Requisitos

- Python 3.8+
- Django 5.2+
- Pillow (para manejo de imágenes)

## 🛠️ Instalación

1. **Clonar el proyecto**:
```bash
git clone <url-del-repositorio>
cd djangotutorial
```

2. **Instalar dependencias**:
```bash
pip install Django Pillow
```

3. **Configurar la base de datos**:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. **Crear superusuario**:
```bash
python manage.py createsuperuser
```

5. **Crear materiales de ejemplo** (opcional):
```bash
python crear_materiales.py
```

6. **Ejecutar el servidor**:
```bash
python manage.py runserver
```

## 🎯 Uso del Sistema

### Para Usuarios

1. **Registro/Login**: Accede a `/registro/` o `/login/` para crear una cuenta o iniciar sesión
2. **Explorar materiales**: En la página principal verás todos los materiales disponibles
3. **Agregar al carrito**: Selecciona cantidad y agrega materiales al carrito
4. **Gestionar carrito**: Ve a `/carrito/` para ver, actualizar o remover items
5. **Realizar pedido**: Confirma tu pedido desde el carrito
6. **Seguir pedidos**: Ve a `/mis-pedidos/` para ver el estado de tus pedidos
7. **Notificaciones**: Recibe alertas cuando tu pedido esté listo

### Para Administradores

1. **Panel de administración**: Accede a `/admin/` con credenciales de superusuario
2. **Gestionar materiales**: Agregar, editar o desactivar materiales
3. **Gestionar pedidos**: Cambiar estado de pedidos y agregar observaciones
4. **Ver notificaciones**: Monitorear todas las notificaciones del sistema
5. **Gestionar usuarios**: Ver y administrar cuentas de usuarios

## 📁 Estructura del Proyecto

```
djangotutorial/
├── mysite/                 # Configuración principal del proyecto
│   ├── settings.py        # Configuraciones de Django
│   ├── urls.py           # URLs principales
│   └── ...
├── tienda/                # Aplicación principal
│   ├── models.py         # Modelos de datos
│   ├── views.py          # Lógica de negocio
│   ├── urls.py           # URLs de la aplicación
│   ├── admin.py          # Configuración del admin
│   └── templates/        # Plantillas HTML
│       └── tienda/
│           ├── base.html
│           ├── home.html
│           ├── carrito.html
│           ├── login.html
│           ├── registro.html
│           ├── mis_pedidos.html
│           ├── detalle_pedido.html
│           ├── notificaciones.html
│           └── perfil.html
├── media/                 # Archivos subidos (imágenes)
├── staticfiles/          # Archivos estáticos
├── db.sqlite3           # Base de datos SQLite
├── manage.py            # Script de gestión de Django
├── crear_materiales.py  # Script para crear datos de ejemplo
└── README.md            # Este archivo
```

## 🗄️ Modelos de Datos

### Material
- **nombre**: Nombre del material
- **descripcion**: Descripción detallada
- **precio**: Precio unitario
- **stock**: Cantidad disponible
- **imagen**: Imagen del material (opcional)
- **activo**: Si está disponible para compra

### Carrito
- **usuario**: Usuario propietario
- **material**: Material en el carrito
- **cantidad**: Cantidad seleccionada
- **fecha_agregado**: Fecha de agregado

### Pedido
- **usuario**: Usuario que realizó el pedido
- **fecha_pedido**: Fecha de creación
- **estado**: Estado del pedido (pendiente, en_proceso, listo, entregado, cancelado)
- **total**: Monto total del pedido
- **observaciones**: Observaciones del administrador

### ItemPedido
- **pedido**: Pedido al que pertenece
- **material**: Material pedido
- **cantidad**: Cantidad pedida
- **precio_unitario**: Precio al momento del pedido

### Notificacion
- **tipo**: Tipo de notificación
- **titulo**: Título de la notificación
- **mensaje**: Mensaje detallado
- **usuario**: Usuario destinatario
- **pedido**: Pedido relacionado (opcional)
- **leida**: Si fue leída

## 🔧 Configuración

### Variables de Entorno
- `SECRET_KEY`: Clave secreta de Django
- `DEBUG`: Modo debug (True/False)
- `ALLOWED_HOSTS`: Hosts permitidos

### Base de Datos
Por defecto usa SQLite. Para producción, configurar PostgreSQL o MySQL en `settings.py`.

## 🚀 Despliegue

### Desarrollo
```bash
python manage.py runserver
```

### Producción
1. Configurar `DEBUG = False`
2. Configurar base de datos de producción
3. Configurar `ALLOWED_HOSTS`
4. Usar servidor WSGI como Gunicorn
5. Configurar servidor web como Nginx

## 📞 Soporte

Para consultas o problemas:
- Email: admin@tiendamateriales.com
- Teléfono: +54 11 1234-5678

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.

---

**Desarrollado con ❤️ usando Django** 