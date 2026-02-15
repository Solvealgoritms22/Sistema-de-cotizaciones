import sys
from services import CotizadorService
from models import Cotizacion

def formatear_moneda(monto):
    """Formatea un número con separadores de miles y decimales regionales (1.234,56)."""
    return "{:,.2f}".format(monto).replace(",", "X").replace(".", ",").replace("X", ".")

def mostrar_menu():
    print("\n" + "="*30)
    print("  SISTEMA DE COTIZACIONES")
    print("="*30)
    print("1. Gestionar Clientes")
    print("2. Gestionar Productos")
    print("3. Crear Nueva Cotización")
    print("4. Listar Cotizaciones")
    print("5. Salir")
    print("="*30)

def gestionar_clientes(service):
    print("\n--- CLIENTES ---")
    print("1. Registrar nuevo cliente")
    print("2. Ver clientes")
    opc = input("Seleccione: ")
    
    if opc == "1":
        nombre = input("Nombre: ")
        correo = input("Correo: ")
        tel = input("Teléfono: ")
        service.registrar_cliente(nombre, correo, tel)
        print("¡Cliente guardado con éxito!")
    elif opc == "2":
        clientes = service.obtener_clientes()
        for idx, c in enumerate(clientes, 1):
            print(f"{idx}. {c.nombre} (ID: {c.id})")

def gestionar_productos(service):
    print("\n--- PRODUCTOS ---")
    print("1. Registrar nuevo producto")
    print("2. Ver productos")
    opc = input("Seleccione: ")
    
    if opc == "1":
        nombre = input("Nombre del producto: ")
        desc = input("Descripción: ")
        precio = float(input("Precio unitario: "))
        service.registrar_producto(nombre, desc, precio)
        print("¡Producto registrado!")
    elif opc == "2":
        productos = service.obtener_productos()
        for idx, p in enumerate(productos, 1):
            print(f"{idx}. {p.nombre} - ${formatear_moneda(p.precio_unitario)} (ID: {p.id})")

def crear_cotizacion(service):
    print("\n--- NUEVA COTIZACIÓN ---")
    clientes = service.obtener_clientes()
    if not clientes:
        print("Error: No hay clientes registrados.")
        return

    for idx, c in enumerate(clientes, 1):
        print(f"{idx}. {c.nombre}")
    
    try:
        idx_cliente = int(input("Seleccione el cliente por número: ")) - 1
        cliente_sel = clientes[idx_cliente]
        
        nueva_cot = Cotizacion(cliente_sel)
        productos = service.obtener_productos()
        
        if not productos:
            print("Error: No hay productos registrados.")
            return

        while True:
            print("\nProductos disponibles:")
            for idx, p in enumerate(productos, 1):
                print(f"{idx}. {p}")
            
            p_idx = int(input("Cód. producto (0 para finalizar): ")) - 1
            if p_idx == -1: break
            
            cant = int(input(f"Cantidad de '{productos[p_idx].nombre}': "))
            nueva_cot.agregar_producto(productos[p_idx], cant)
            print("Item agregado.")

        if nueva_cot.items:
            id_gen = service.guardar_cotizacion(nueva_cot)
            print(f"\n¡Cotización generada exitosamente con ID: {id_gen}!")
            print(f"Total con IVA (15%): ${formatear_moneda(nueva_cot.calcular_total())}")
        else:
            print("Cotización vacía, no se guardó.")
            
    except (ValueError, IndexError):
        print("Entrada inválida. Intente de nuevo.")

def main():
    service = CotizadorService()
    
    while True:
        mostrar_menu()
        opcion = input("Elija una opción: ")
        
        if opcion == "1":
            gestionar_clientes(service)
        elif opcion == "2":
            gestionar_productos(service)
        elif opcion == "3":
            crear_cotizacion(service)
        elif opcion == "4":
            print("\n--- RESUMEN DE COTIZACIONES ---")
            cots = service.listar_cotizaciones()
            print(f"{'ID':<5} | {'Cliente':<20} | {'Fecha':<20} | {'Total':<10}")
            print("-" * 60)
            for c in cots:
                print(f"{c[0]:<5} | {c[1]:<20} | {c[2]:<20} | ${formatear_moneda(c[3])}")
        elif opcion == "5":
            print("Vuelve pronto. ¡Ten un excelente día!")
            sys.exit()
        else:
            print("Opción no válida.")

# El bloque 'if __name__ == "__main__":' asegura que el programa
# solo se ejecute si se llama directamente a este archivo.
if __name__ == "__main__":
    main()
