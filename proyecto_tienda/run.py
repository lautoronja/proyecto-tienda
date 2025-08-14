#!/usr/bin/env python
"""
Script de gestión para el Sistema de Tienda de Materiales
"""
import os
import sys
import subprocess
import django

def setup_django():
    """Configurar Django"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
    django.setup()

def run_command(command):
    """Ejecutar comando del sistema"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error ejecutando comando: {e}")
        print(f"Salida de error: {e.stderr}")
        return False

def main():
    """Función principal"""
    if len(sys.argv) < 2:
        print("""
Sistema de Tienda de Materiales - Script de Gestión

Uso: python run.py [comando]

Comandos disponibles:
  install     - Instalar dependencias
  migrate     - Ejecutar migraciones
  createsuperuser - Crear superusuario
  loaddata    - Cargar datos de ejemplo
  runserver   - Ejecutar servidor de desarrollo
  shell       - Abrir shell de Django
  test        - Ejecutar tests
  help        - Mostrar esta ayuda
        """)
        return

    command = sys.argv[1]

    if command == "install":
        print("Instalando dependencias...")
        run_command("pip install -r requirements.txt")
        
    elif command == "migrate":
        print("Ejecutando migraciones...")
        run_command("python manage.py makemigrations")
        run_command("python manage.py migrate")
        
    elif command == "createsuperuser":
        print("Creando superusuario...")
        run_command("python manage.py createsuperuser")
        
    elif command == "loaddata":
        print("Cargando datos de ejemplo...")
        run_command("python crear_materiales.py")
        
    elif command == "runserver":
        print("Iniciando servidor de desarrollo...")
        print("Accede a: http://127.0.0.1:8000/")
        print("Panel admin: http://127.0.0.1:8000/admin/")
        run_command("python manage.py runserver")
        
    elif command == "shell":
        print("Abriendo shell de Django...")
        run_command("python manage.py shell")
        
    elif command == "test":
        print("Ejecutando tests...")
        run_command("python manage.py test")
        
    elif command == "help":
        main()
        
    else:
        print(f"Comando '{command}' no reconocido.")
        print("Usa 'python run.py help' para ver comandos disponibles.")

if __name__ == "__main__":
    main() 