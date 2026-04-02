from django.shortcuts import render
from .models import Categoria, Cliente, Producto, Sucursal, Vendedor, MetodoPago # [cite: 208, 209]

def lista_categorias(request):
    categorias = Categoria.objects.all() # [cite: 210, 211]
    return render(request, 'catalogos/lista_categorias.html', {'categorias': categorias}) # [cite: 212]

def lista_clientes(request):
    clientes = Cliente.objects.all() # [cite: 213, 214]
    return render(request, 'catalogos/lista_clientes.html', {'clientes': clientes}) # [cite: 215]

def lista_productos(request):
    productos = Producto.objects.select_related('categoria').all() # [cite: 216, 217]
    return render(request, 'catalogos/lista_productos.html', {'productos': productos}) # [cite: 218]

def lista_sucursales(request):
    sucursales = Sucursal.objects.all() # [cite: 220, 221]
    return render(request, 'catalogos/lista_sucursales.html', {'sucursales': sucursales}) # [cite: 222]

def lista_vendedores(request):
    vendedores = Vendedor.objects.select_related('sucursal').all() # [cite: 223, 224]
    return render(request, 'catalogos/lista_vendedores.html', {'vendedores': vendedores}) # [cite: 225]

def lista_metodos_pago(request):
    metodos = MetodoPago.objects.all() # [cite: 226, 227]
    return render(request, 'catalogos/lista_metodos_pago.html', {'metodos': metodos}) # [cite: 228]