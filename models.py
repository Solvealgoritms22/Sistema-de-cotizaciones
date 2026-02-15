class Cliente:
    """Representa a un cliente del sistema."""
    def __init__(self, id_cliente, nombre, correo, telefono):
        self.id = id_cliente
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    def __str__(self):
        return f"Cliente: {self.nombre} ({self.correo})"

class Producto:
    """Representa un artículo o servicio para cotizar."""
    def __init__(self, id_producto, nombre, descripcion, precio_unitario):
        self.id = id_producto
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio_unitario = precio_unitario

    def __str__(self):
        return f"{self.nombre} - ${self.precio_unitario:.2f}"

class ItemCotizacion:
    """Un renglón individual dentro de una cotización."""
    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad
        self.precio_aplicado = producto.precio_unitario

    def calcular_subtotal(self):
        return self.precio_aplicado * self.cantidad

class Cotizacion:
    """
    Agrupa los productos solicitados por un cliente y 
    realiza los cálculos finales.
    """
    IVA = 0.18 # 18% de impuesto

    def __init__(self, cliente):
        self.cliente = cliente
        self.items = []
        self.fecha = None
        self.id = None

    def agregar_producto(self, producto, cantidad):
        nuevo_item = ItemCotizacion(producto, cantidad)
        self.items.append(nuevo_item)

    def calcular_total(self):
        subtotal = sum(item.calcular_subtotal() for item in self.items)
        impuesto = subtotal * self.IVA
        return subtotal + impuesto
