from services import CotizadorService

def seed():
    service = CotizadorService()
    
    # 5 Productos tecnológicos más
    productos = [
        ("NVIDIA RTX 5090", "Tarjeta gráfica de última generación 32GB VRAM", 2199.99),
        ("MacBook Pro M4 Max", "Laptop para profesionales, 64GB RAM, 2TB SSD", 3899.00),
        ("Sony A7S III", "Cámara Mirrorless 4K 120fps p/ video profesional", 3499.50),
        ("DJI Mavic 4 Pro", "Dron con cámara Hasselblad y sensores 360", 2899.00),
        ("Samsung Odyssey Ark G9", "Monitor Curvo 55 pulgadas 165Hz Mini-LED", 2499.99)
    ]
    
    for p in productos:
        service.registrar_producto(p[0], p[1], p[2])
        
    # 3 Clientes más
    clientes = [
        ("Tech Solutions Inc.", "contacto@techsolutions.com", "+1 555-0102"),
        ("Creativos Digitales S.A.", "ventas@creativos.com", "+56 9 8234 5678"),
        ("Mónica Geller - Gastronomía", "monica@centralperk.com", "+1 212-555-1234")
    ]
    
    for c in clientes:
        service.registrar_cliente(c[0], c[1], c[2])

    print("¡Base de datos poblada con éxito!")

if __name__ == "__main__":
    seed()
