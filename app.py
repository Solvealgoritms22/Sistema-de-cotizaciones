from flask import Flask, render_template, request, jsonify
from services import CotizadorService
from models import Cotizacion, Producto
import os

app = Flask(__name__)
service = CotizadorService()

# --- Rutas de Navegación ---
@app.route('/')
def index():
    """Sirve la página principal de la aplicación."""
    return render_template('index.html')

# --- API Endpoints ---

@app.route('/api/clientes', methods=['GET'])
def get_clientes():
    clientes = service.obtener_clientes()
    return jsonify([{
        'id': c.id, 
        'nombre': c.nombre, 
        'correo': c.correo, 
        'telefono': c.telefono
    } for c in clientes])

@app.route('/api/clientes', methods=['POST'])
def add_cliente():
    data = request.json
    cliente_id = service.registrar_cliente(data['nombre'], data['correo'], data['telefono'])
    return jsonify({'id': cliente_id, 'status': 'success'})

@app.route('/api/productos', methods=['GET'])
def get_productos():
    productos = service.obtener_productos()
    return jsonify([{
        'id': p.id, 
        'nombre': p.nombre, 
        'descripcion': p.descripcion, 
        'precio': p.precio_unitario
    } for p in productos])

@app.route('/api/productos', methods=['POST'])
def add_producto():
    data = request.json
    prod_id = service.registrar_producto(data['nombre'], data['descripcion'], float(data['precio']))
    return jsonify({'id': prod_id, 'status': 'success'})

@app.route('/api/cotizaciones', methods=['GET'])
def get_cotizaciones():
    cots = service.listar_cotizaciones()
    return jsonify([{
        'id': c[0],
        'cliente': c[1],
        'fecha': c[2],
        'total': c[3]
    } for c in cots])

@app.route('/api/cotizaciones', methods=['POST'])
def create_cotizacion():
    data = request.json
    # Obtener el cliente
    clientes = service.obtener_clientes()
    cliente_sel = next((c for c in clientes if c.id == int(data['cliente_id'])), None)
    
    if not cliente_sel:
        return jsonify({'error': 'Cliente no encontrado'}), 404
        
    nueva_cot = Cotizacion(cliente_sel)
    
    # Obtener todos los productos para referencia
    productos_db = service.obtener_productos()
    
    for item in data['items']:
        prod = next((p for p in productos_db if p.id == int(item['id'])), None)
        if prod:
            nueva_cot.agregar_producto(prod, int(item['cantidad']))
            
    if not nueva_cot.items:
        return jsonify({'error': 'La cotización no tiene items'}), 400
        
    cot_id = service.guardar_cotizacion(nueva_cot)
    return jsonify({
        'id': cot_id,
        'total': nueva_cot.calcular_total(),
        'status': 'success'
    })

@app.route('/api/cotizaciones/<int:id>', methods=['DELETE'])
def delete_cotizacion(id):
    """Elimina una cotización y sus ítems asociados."""
    # Primero eliminar ítems
    service.db.ejecutar("DELETE FROM item_cotizacion WHERE cotizacion_id = ?", (id,))
    # Luego eliminar encabezado
    service.db.ejecutar("DELETE FROM cotizaciones WHERE id = ?", (id,))
    return jsonify({'status': 'success'})

@app.route('/api/cotizaciones/<int:id>', methods=['GET'])
def get_cotizacion_detalle(id):
    cot = service.obtener_cotizacion_por_id(id)
    if not cot:
        return jsonify({'error': 'Cotización no encontrada'}), 404
    return jsonify(cot)

if __name__ == '__main__':
    # El servidor corre en modo debug para desarrollo fácil
    app.run(debug=True, port=5000)
