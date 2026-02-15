from models import Producto, Cliente, Cotizacion

def test_calculo_total():
    """Prueba que el cálculo del total con IVA (15%) sea correcto."""
    cliente = Cliente(1, "Test", "test@mail.com", "123")
    producto = Producto(1, "Laptop", "Gamer", 1000.0)
    
    cot = Cotizacion(cliente)
    cot.agregar_producto(producto, 1)
    
    # Subtotal: 1000
    # IVA (15%): 150
    # Total: 1150
    total = cot.calcular_total()
    
    print(f"Resultado test: {total}")
    assert total == 1150.0, f"Error esperado 1150, se obtuvo {total}"
    print("¡Test de cálculo aprobado!")

if __name__ == "__main__":
    test_calculo_total()
