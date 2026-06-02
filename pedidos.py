from flask import Blueprint, request, jsonify
from config import get_connection

pedidos_bp = Blueprint('pedidos', __name__)

@pedidos_bp.route('/pedidos', methods=['POST'])
def crear_pedido():
    conn = None
    cursor = None
    try:
        data = request.get_json()
        id_cliente = data.get('id_cliente')
        total = data.get('total')

        if not id_cliente or total is None:
            return jsonify({'error': 'Faltan datos obligatorios (id_cliente, total)'}), 400

        conn = get_connection()
        if conn is None:
            return jsonify({'error': 'Error de conexión con la base de datos local'}), 500
            
        cursor = conn.cursor()
        
        query = """
            INSERT INTO pedidos (id_cliente, total_pedido, estado_pedido, metodo_envio) 
            VALUES (%s, %s, 'Pendiente', 'Endosado de Prueba') 
            RETURNING id_pedidos;
        """
        
        cursor.execute(query, (id_cliente, total))
        
        id_pedido_generado = cursor.fetchone()[0]
        
        conn.commit()
        return jsonify({
            'success': True, 
            'mensaje': 'Pedido registrado con éxito en la base de datos local',
            'id_pedido': id_pedido_generado
        }), 200

    except Exception as e:
        if conn: conn.rollback()
        return jsonify({'error': f'Error en base de datos: {str(e)}'}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()