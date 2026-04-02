from django.contrib import admin
from .models import Venta, DetalleVenta

class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 1 # Te permite agregar un producto extra fácilmente

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('folio', 'fecha', 'cliente', 'sucursal', 'total') # Columnas que verás en la lista
    inlines = [DetalleVentaInline] # Aquí es donde ocurre la magia de ver productos dentro de la venta

@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = ('venta', 'producto', 'cantidad', 'precio_unitario', 'importe')