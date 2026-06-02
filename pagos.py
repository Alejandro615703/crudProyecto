from flask import Blueprint, request, jsonify
from config import get_connection
import psycopg2

pagos_bp = Blueprint('pagos', __name__)

@pagos_bp.route('/pagos', methods=['POST'])
def registrar_pago():
    conn = None
    cursor = None
    try:
        data = request.get_json()
        metodo_pago = data.get('metodo_pago')
        fecha = data.get('fecha')
        total = data.get('total')
        id_pedidos = data.get('id_pedidos')
        
        conn = get_connection()
        if conn is None: return jsonify({'error': 'Error de conexión'}), 500
        
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO pagos (metodo_pago, fecha, total, id_pedidos)
            VALUES (%s, %s, %s, %s);
        """, (metodo_pago, fecha, total, id_pedidos))
        
        conn.commit()
        return jsonify({'mensaje': 'Pago registrado con éxito'}), 201
    except psycopg2.Error as e:
        if conn: conn.rollback()
        return jsonify({'error': f'Error en PostgreSQL: {e.pgerror}'}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()