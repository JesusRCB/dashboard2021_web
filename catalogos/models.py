from django.db import models

# Tabla para las categorías de productos 
class Categoria(models.Model):
    nombre = models.CharField(max_length=100) # 
    def __str__(self):
        return self.nombre # [cite: 136, 137]

# Tabla para las sucursales [cite: 138]
class Sucursal(models.Model):
    nombre = models.CharField(max_length=100) # [cite: 139]
    ciudad = models.CharField(max_length=100, blank=True, null=True) # [cite: 140]
    estado = models.CharField(max_length=100, blank=True, null=True) # [cite: 140]
    pais = models.CharField(max_length=100, blank=True, null=True) # [cite: 141]
    def __str__(self):
        return f"{self.nombre} - {self.ciudad}" # [cite: 142, 143]

# Tabla para los métodos de pago [cite: 144]
class MetodoPago(models.Model):
    nombre = models.CharField(max_length=100) # [cite: 145]
    def __str__(self):
        return self.nombre # [cite: 146, 147]

# Tabla para los clientes [cite: 148]
class Cliente(models.Model):
    nombre = models.CharField(max_length=150) # [cite: 149]
    def __str__(self):
        return self.nombre # [cite: 150, 151]

# Tabla para los vendedores, ligados a una sucursal [cite: 152]
class Vendedor(models.Model):
    nombre = models.CharField(max_length=150) # [cite: 153]
    sucursal = models.ForeignKey(Sucursal, on_delete=models.CASCADE) # 
    def __str__(self):
        return self.nombre # [cite: 155, 156]

# Tabla para los productos, ligados a una categoría [cite: 157]
class Producto(models.Model):
    codigo = models.CharField(max_length=50) # [cite: 158]
    nombre = models.CharField(max_length=150) # [cite: 158]
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE) # 
    precio = models.DecimalField(max_digits=12, decimal_places=2, default=0) # 
    def __str__(self):
        return f"{self.codigo} - {self.nombre}" # [cite: 160, 161]