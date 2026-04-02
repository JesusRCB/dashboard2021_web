from django.core.management.base import BaseCommand
from openpyxl import load_workbook
from decimal import Decimal
from catalogos.models import Categoria, Sucursal, MetodoPago, Cliente, Vendedor, Producto
from ventas.models import Venta, DetalleVenta

class Command(BaseCommand):
    help = 'Importa datos desde el archivo Excel DashBoard2021.xlsx'

    def add_arguments(self, parser):
        # Esto nos permite escribir el nombre del archivo en la terminal
        parser.add_argument('--archivo', type=str, required=True)

    def handle(self, *args, **options):
        nombre_archivo = options['archivo']
        
        try:
            # 1. Cargar el libro de Excel
            self.stdout.write("Leyendo el archivo Excel...")
            wb = load_workbook(nombre_archivo, data_only=True)
            
            # 2. Seleccionar la hoja (Asegúrate que se llame exactamente así en tu Excel)
            ws = wb['BaseDe Datos'] 
            
            # Convertimos las filas en una lista para manejarlas fácil
            filas = list(ws.iter_rows(values_only=True))
            encabezados = filas[0] # La primera fila son los títulos
            datos = filas[1:]      # El resto es la información

            self.stdout.write(f"Procesando {len(datos)} registros. Esto puede tardar un poco...")

            for fila in datos:
                # Unimos el encabezado con el valor de la fila para leerlo como un diccionario
                reg = dict(zip(encabezados, fila))
                
                # --- PASO A: Crear los catálogos (Si no existen, los crea; si existen, los usa) ---
                cat, _ = Categoria.objects.get_or_create(nombre=str(reg['Categoria']).strip())
                
                suc, _ = Sucursal.objects.get_or_create(
                    nombre=str(reg['Sucursal']).strip(),
                    defaults={
                        'ciudad': reg['Ciudad'],
                        'estado': reg['Estado'],
                        'pais': reg['Pais']
                    }
                )

                met, _ = MetodoPago.objects.get_or_create(nombre=str(reg['Metodo Pago']).strip())
                cli, _ = Cliente.objects.get_or_create(nombre=str(reg['Cliente']).strip())
                
                ven, _ = Vendedor.objects.get_or_create(
                    nombre=str(reg['Vendedor']).strip(),
                    defaults={'sucursal': suc}
                )

                prod, _ = Producto.objects.get_or_create(
                    codigo=str(reg['CodigoProducto']).strip(),
                    defaults={
                        'nombre': reg['Producto'],
                        'categoria': cat,
                        'precio': Decimal(str(reg['PrecioUnitario'] or 0))
                    }
                )

                # --- PASO B: Crear la Venta (Cabecera) ---
                venta, creada = Venta.objects.get_or_create(
                    folio=str(reg['Documento']).strip(),
                    defaults={
                        'fecha': reg['Fecha'],
                        'cliente': cli,
                        'sucursal': suc,
                        'vendedor': ven,
                        'metodo_pago': met,
                        'total': Decimal(str(reg['Total'] or 0))
                    }
                )

                # --- PASO C: Crear el Detalle de la Venta ---
                DetalleVenta.objects.create(
                    venta=venta,
                    producto=prod,
                    cantidad=Decimal(str(reg['Cantidad'] or 0)),
                    precio_unitario=Decimal(str(reg['PrecioUnitario'] or 0)),
                    importe=Decimal(str(reg['Importe'] or 0))
                )

            self.stdout.write(self.style.SUCCESS('¡Éxito! Los datos se han importado correctamente.'))

        except KeyError as e:
            self.stdout.write(self.style.ERROR(f"Error: No se encontró la columna {e} en el Excel."))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Ocurrió un error inesperado: {e}"))