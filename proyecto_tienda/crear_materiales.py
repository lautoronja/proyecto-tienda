#!/usr/bin/env python
import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from tienda.models import Material

# Crear materiales de ejemplo
materiales = [
    {
        'nombre': 'Cemento Portland',
        'descripcion': 'Cemento de alta calidad para construcción. Ideal para estructuras y acabados.',
        'precio': 15.50,
        'stock': 100
    },
    {
        'nombre': 'Ladrillos Comunes',
        'descripcion': 'Ladrillos de arcilla cocida. Dimensiones estándar 24x11x6 cm.',
        'precio': 2.30,
        'stock': 500
    },
    {
        'nombre': 'Arena Fina',
        'descripcion': 'Arena para mezclas de construcción. Granulometría controlada.',
        'precio': 8.75,
        'stock': 200
    },
    {
        'nombre': 'Varillas de Acero',
        'descripcion': 'Varillas de 6mm para refuerzo estructural. Longitud 6 metros.',
        'precio': 12.00,
        'stock': 50
    },
    {
        'nombre': 'Pintura Interior',
        'descripcion': 'Pintura acrílica para interiores. Cubre 12m² por litro.',
        'precio': 25.80,
        'stock': 30
    },
    {
        'nombre': 'Cal Hidratada',
        'descripcion': 'Cal para revoques y pinturas. Presentación en bolsa de 25kg.',
        'precio': 5.90,
        'stock': 75
    },
    {
        'nombre': 'Alambre de Construcción',
        'descripcion': 'Alambre galvanizado para amarre de varillas. Rollo de 50kg.',
        'precio': 18.50,
        'stock': 25
    },
    {
        'nombre': 'Malla Metálica',
        'descripcion': 'Malla electrosoldada para refuerzo. Dimensiones 2.4x6 metros.',
        'precio': 45.00,
        'stock': 15
    }
]

# Crear los materiales
for material_data in materiales:
    material, created = Material.objects.get_or_create(
        nombre=material_data['nombre'],
        defaults=material_data
    )
    if created:
        print(f"✓ Material creado: {material.nombre}")
    else:
        print(f"⚠ Material ya existe: {material.nombre}")

print(f"\nTotal de materiales en la base de datos: {Material.objects.count()}") 