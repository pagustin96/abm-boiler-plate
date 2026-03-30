# Test Wizard - Sistema ABM Django

Sistema de gestión de productos con operaciones CRUD completas (Alta, Baja, Modificación).

## Características

- **Alta**: Crear nuevos productos con nombre, descripción, precio, stock y estado
- **Baja**: Eliminar productos con confirmación
- **Modificación**: Editar productos existentes
- **Listado**: Ver todos los productos en formato tabla
- **Detalle**: Ver información completa de cada producto
- **Panel de administración**: Interfaz Django Admin incluida

## Instalación

### 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 2. Ejecutar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Crear superusuario (opcional, para acceder al admin)

```bash
python manage.py createsuperuser
```

### 4. Ejecutar el servidor

```bash
python manage.py runserver
```

## Uso

### Interfaz Web

Accede a `http://localhost:8000/` para usar la interfaz web:

- **/** - Lista de productos
- **/crear/** - Crear nuevo producto
- **/<id>/** - Ver detalles de un producto
- **/<id>/editar/** - Editar un producto
- **/<id>/eliminar/** - Eliminar un producto

### Panel de Administración

Accede a `http://localhost:8000/admin/` con las credenciales del superusuario.

## Estructura del Proyecto

```
Test Wizard/
├── manage.py
├── requirements.txt
├── test_wizard/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── productos/
│   ├── __init__.py
│   ├── models.py      # Modelo Producto
│   ├── views.py       # Vistas CRUD
│   ├── forms.py       # Formularios
│   ├── urls.py        # URLs de la app
│   ├── admin.py       # Configuración del admin
│   └── apps.py
└── templates/
    ├── base.html      # Template base
    └── productos/
        ├── lista.html              # Lista de productos
        ├── form.html               # Formulario crear/editar
        ├── detalle.html            # Detalle del producto
        └── confirmar_eliminar.html # Confirmación de eliminación
```

## Modelo de Datos

### Producto

- **nombre**: CharField (200 caracteres)
- **descripcion**: TextField (opcional)
- **precio**: DecimalField (10 dígitos, 2 decimales)
- **stock**: IntegerField
- **activo**: BooleanField (por defecto: True)
- **fecha_creacion**: DateTimeField (auto)
- **fecha_actualizacion**: DateTimeField (auto)

## Tecnologías

- Django 4.2+
- Bootstrap 5.3
- Bootstrap Icons
- SQLite (base de datos por defecto)
