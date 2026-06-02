from flask import Blueprint, jsonify
from config import get_connection

producto_bp = Blueprint('producto', __name__)

@producto_bp.route('/producto', methods=['GET'])
def obtener_productos():
    conn = None
    cursor = None
    try:
        conn = get_connection()
        if conn is None:
            return jsonify({'error': 'Error de conexión local con la base de datos'}), 500
        
        cursor = conn.cursor()
        query = "SELECT id_producto, nombre, descripcion, precio, stock FROM producto ORDER BY id_producto ASC;"
        cursor.execute(query)
        
        columnas = ['id_producto', 'nombre', 'descripcion', 'precio', 'stock']
        resultado = []
        
        for fila in cursor.fetchall():
            fila_lista = list(fila)
            fila_lista[3] = float(fila_lista[3]) if fila_lista[3] is not None else 0.0
            resultado.append(dict(zip(columnas, fila_lista)))
            
        return jsonify(resultado), 200
    except Exception as e:
        return jsonify({'error': f'Error al obtener productos: {str(e)}'}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()