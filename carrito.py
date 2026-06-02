# backend/carrito.py
from flask import Blueprint, request, jsonify
from config import get_connection

carrito_bp = Blueprint('carrito', __name__)

@carrito_bp.route('/carrito/<int:id_cliente>', methods=['GET'])
def obtener_carrito(id_cliente):
    conn = None
    cursor = None
    try:
        conn = get_connection()
        if conn is None:
            return jsonify({'error': 'Error de conexión con la base de datos local'}), 500
            
        cursor = conn.cursor()
        query = """
            SELECT c.id_producto, p.nombre, p.descripcion, p.precio, c.cantidad
            FROM carrito c
            JOIN producto p ON c.id_producto = p.id_producto
            WHERE c.id_cliente = %s;
        """
        cursor.execute(query, (id_cliente,))
        
        columnas = ['id_producto', 'nombre', 'descripcion', 'precio', 'cantidad']
        resultado = []
        for fila in cursor.fetchall():
            fila_lista = list(fila)
            fila_lista[3] = float(fila_lista[3]) if fila_lista[3] is not None else 0.0
            fila_lista[4] = int(fila_lista[4]) if fila_lista[4] is not None else 0
            resultado.append(dict(zip(columnas, fila_lista)))
            
        return jsonify(resultado), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

@carrito_bp.route('/carrito', methods=['POST'])
def agregar_al_carrito():
    conn = None
    cursor = None
    try:
        data = request.get_json()
        id_cliente = data.get('id_cliente')
        id_producto = data.get('id_producto')
        cantidad = data.get('cantidad', 1)

        if not id_cliente or not id_producto:
            return jsonify({'error': 'Faltan datos obligatorios'}), 400

        conn = get_connection()
        if conn is None:
            return jsonify({'error': 'Error de conexión con la base de datos local'}), 500
            
        cursor = conn.cursor()
        query = """
            INSERT INTO carrito (id_cliente, id_producto, cantidad) 
            VALUES (%s, %s, %s)
            ON CONFLICT (id_cliente, id_producto) 
            DO UPDATE SET cantidad = carrito.cantidad + EXCLUDED.cantidad;
        """
        cursor.execute(query, (id_cliente, id_producto, cantidad))
        conn.commit()
        return jsonify({'success': True, 'mensaje': 'Añadido al carrito con éxito'}), 200
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

@carrito_bp.route('/carrito/eliminar', methods=['POST'])
def eliminar_del_carrito():
    conn = None
    cursor = None
    try:
        data = request.get_json()
        id_cliente = data.get('id_cliente')
        id_producto = data.get('id_producto')

        if not id_cliente or not id_producto:
            return jsonify({'error': 'Faltan datos requeridos (id_cliente, id_producto)'}), 400

        conn = get_connection()
        if conn is None:
            return jsonify({'error': 'Error de conexión local con PostgreSQL'}), 500
            
        cursor = conn.cursor()
        query = "DELETE FROM carrito WHERE id_cliente = %s AND id_producto = %s;"
        cursor.execute(query, (id_cliente, id_producto))
        conn.commit()
        return jsonify({'success': True, 'mensaje': 'Eliminado del carrito con éxito'}), 200
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

@carrito_bp.route('/carrito/vaciar', methods=['POST'])
def vaciar_carrito():
    conn = None
    cursor = None
    try:
        data = request.get_json()
        id_cliente = data.get('id_cliente')

        if not id_cliente:
            return jsonify({'error': 'Falta el id_cliente para vaciar el carrito'}), 400

        conn = get_connection()
        if conn is None:
            return jsonify({'error': 'Error de conexión con la base de datos local'}), 500
            
        cursor = conn.cursor()
        query = "DELETE FROM carrito WHERE id_cliente = %s;"
        cursor.execute(query, (id_cliente,))
        conn.commit()
        
        return jsonify({'success': True, 'mensaje': 'Carrito vaciado por completo'}), 200
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({'error': f'Error al vaciar el carrito: {str(e)}'}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()