from flask import Flask
from flask_cors import CORS

from clientes import clientes_bp
from producto import producto_bp
from carrito import carrito_bp
from pedidos import pedidos_bp
from pagos import pagos_bp

app = Flask(__name__)

CORS(app, resources={r"/*": {"origins": "*"}})

app.register_blueprint(clientes_bp)
app.register_blueprint(producto_bp)
app.register_blueprint(carrito_bp)
app.register_blueprint(pedidos_bp)
app.register_blueprint(pagos_bp)

@app.route('/', methods=['GET'])
def index():
    return {"status": "Servidor Backend corriendo localmente con éxito"}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)