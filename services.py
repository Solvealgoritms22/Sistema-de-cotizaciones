from db import GestorDB
from models import Cliente, Producto, Cotizacion, ItemCotizacion

class CotizadorService:
    """
    Clase de servicio que conecta la lógica de negocio (modelos)
    con la persistencia (base de datos).
    """
    def __init__(self):
        self.db = GestorDB()

    # --- Gestión de Clientes ---
    def registrar_cliente(self, nombre, correo, telefono):
        query = "INSERT INTO clientes (nombre, correo, telefono) VALUES (?, ?, ?)"
        return self.db.ejecutar(query, (nombre, correo, telefono))

    def obtener_clientes(self):
        datos = self.db.consultar("SELECT * FROM clientes")
        return [Cliente(*d) for d in datos]

    # --- Gestión de Productos ---
    def registrar_producto(self, nombre, descripcion, precio):
        query = "INSERT INTO productos (nombre, descripcion, precio_unitario) VALUES (?, ?, ?)"
        return self.db.ejecutar(query, (nombre, descripcion, precio))

    def obtener_productos(self):
        datos = self.db.consultar("SELECT * FROM productos")
        return [Producto(*d) for d in datos]

    # --- Gestión de Cotizaciones ---
    def guardar_cotizacion(self, cotizacion):
        """
        Guarda una cotización completa con todos sus ítems 
        dentro de la base de datos.
        """
        total = cotizacion.calcular_total()
        # Insertar encabezado
        cot_id = self.db.ejecutar(
            "INSERT INTO cotizaciones (cliente_id, total) VALUES (?, ?)",
            (cotizacion.cliente.id, total)
        )
        
        # Insertar ítems
        for item in cotizacion.items:
            self.db.ejecutar(
                "INSERT INTO item_cotizacion (cotizacion_id, producto_id, cantidad, precio_aplicado) VALUES (?, ?, ?, ?)",
                (cot_id, item.producto.id, item.cantidad, item.precio_aplicado)
            )
        return cot_id

    def listar_cotizaciones(self):
        """Obtiene un resumen de todas las cotizaciones guardadas."""
        query = """
            SELECT c.id, cl.nombre, c.fecha, c.total 
            FROM cotizaciones c
            JOIN clientes cl ON c.cliente_id = cl.id
        """
        return self.db.consultar(query)

    def obtener_cotizacion_por_id(self, cot_id):
        """Obtiene una cotización detallada con sus ítems y datos del cliente."""
        # 1. Obtener encabezado y cliente
        query_cab = """
            SELECT c.id, c.fecha, c.total, cl.nombre, cl.correo, cl.telefono
            FROM cotizaciones c
            JOIN clientes cl ON c.cliente_id = cl.id
            WHERE c.id = ?
        """
        cab = self.db.consultar(query_cab, (cot_id,))
        if not cab: return None
        
        # 2. Obtener ítems
        query_items = """
            SELECT p.nombre, i.cantidad, i.precio_aplicado
            FROM item_cotizacion i
            JOIN productos p ON i.producto_id = p.id
            WHERE i.cotizacion_id = ?
        """
        items = self.db.consultar(query_items, (cot_id,))
        
        return {
            'id': cab[0][0],
            'fecha': cab[0][1],
            'total': cab[0][2],
            'cliente': {
                'nombre': cab[0][3],
                'correo': cab[0][4],
                'telefono': cab[0][5]
            },
            'items': [{
                'producto': row[0],
                'cantidad': row[1],
                'precio': row[2],
                'subtotal': row[1] * row[2]
            } for row in items]
        }
