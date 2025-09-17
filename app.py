from flask import Flask, jsonify, request

app = Flask(__name__)

# Lista inicial de productos
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5590},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

# Ruta principal
@app.route('/')
def inicio():
    return "Bienvenido al sistema de productos"

# Ruta /acerca
@app.route('/acerca')
def acerca():
    return jsonify({
        "aplicacion": "Gestion de Productos",
        "version": 1.0,
        "autor": "FERNANDO HUANCA QUISPE"
    })

# Ejercicio 2 - API de productos
@app.route('/productos', methods=['GET'])
def obtener_productos():
    return jsonify(productos)

@app.route('/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    producto = next((p for p in productos if p['id'] == id), None)
    if producto:
        return jsonify(producto)
    return jsonify({"error": "Producto no encontrado"}), 404

@app.route('/productos', methods=['POST'])
def agregar_producto():
    try:
        nuevo_producto = request.get_json()
        
        # Validar que tenga los campos necesarios
        if not nuevo_producto or 'nombre' not in nuevo_producto or 'precio' not in nuevo_producto:
            return jsonify({"error": "Datos incompletos"}), 400
        
        # Generar nuevo ID
        nuevo_id = max(p['id'] for p in productos) + 1 if productos else 1
        
        # Crear producto
        producto = {
            "id": nuevo_id,
            "nombre": nuevo_producto['nombre'],
            "precio": nuevo_producto['precio']
        }
        
        productos.append(producto)
        return jsonify({"mensaje": "Producto agregado correctamente"}), 201
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    global productos
    producto = next((p for p in productos if p['id'] == id), None)
    
    if producto:
        productos = [p for p in productos if p['id'] != id]
        return jsonify({"mensaje": "Producto eliminado correctamente"})
    
    return jsonify({"error": "Producto no encontrado"}), 404

if __name__ == '__main__':
    app.run(debug=True)