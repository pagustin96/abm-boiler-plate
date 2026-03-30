from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Producto
from .forms import ProductoForm


def producto_lista(request):
    """Lista todos los productos"""
    productos = Producto.objects.all()
    return render(request, 'productos/lista.html', {'productos': productos})


def producto_crear(request):
    """Crear un nuevo producto"""
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto creado exitosamente.')
            return redirect('producto_lista')
    else:
        form = ProductoForm()
    return render(request, 'productos/form.html', {'form': form, 'accion': 'Crear'})


def producto_editar(request, pk):
    """Editar un producto existente"""
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto actualizado exitosamente.')
            return redirect('producto_lista')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'productos/form.html', {'form': form, 'accion': 'Editar'})


def producto_eliminar(request, pk):
    """Eliminar un producto"""
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        messages.success(request, 'Producto eliminado exitosamente.')
        return redirect('producto_lista')
    return render(request, 'productos/confirmar_eliminar.html', {'producto': producto})


def producto_detalle(request, pk):
    """Ver detalles de un producto"""
    producto = get_object_or_404(Producto, pk=pk)
    return render(request, 'productos/detalle.html', {'producto': producto})
