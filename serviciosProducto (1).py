from flask import Flask,request,jsonify
from Producto import Producto
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
productos = []

p1 = Producto("Crema",2300,5)
p2 = Producto("Lapiz",1200,2)
productos.append(p1.to_json())
productos.append(p2.to_json())

for elemento in productos:
    print(elemento)

@app.route('/listarProductos',methods=['GET'])
def listar():
    return jsonify(productos)

@app.route('/agregarProducto',methods=['POST'])
def agregar():
    datos = request.get_json()
    nombre = datos.get('nombre')
    precio = datos.get('precio')
    cantidad = datos.get('cantidad')
    nuevoProducto = Producto(nombre,precio,cantidad)
    productos.append(nuevoProducto.to_json())
    return jsonify({
        "mensaje": "Producto agregado"
    })


if __name__ == '__main__':
    app.run(debug=True)