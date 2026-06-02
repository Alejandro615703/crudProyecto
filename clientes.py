from flask import Blueprint, request, jsonify
from config import get_connection

clientes_bp = Blueprint('clientes', __name__)

@clientes_bp.route('/clientes', methods=['POST'])
def registrar_cliente():
    conn = None
    cursor = None
    try:
        data = request.get_json()
        nombre = data.get('nombre')
        correo = data.get('correo_electronico')
        contrasena = data.get('contrasena')
        telefono = data.get('telefono')
        direccion = data.get('direccion')

        if not nombre or not correo or not contrasena:
            return jsonify({'error': 'Faltan campos obligatorios'}), 400

        conn = get_connection()
        if conn is None:
            return jsonify({'error': 'Error de conexión con la base de datos local'}), 500
        
        cursor = conn.cursor()
        query = """
            INSERT INTO clientes (nombre, correo_electronico, contrasena, telefono, direccion)
            VALUES (%s, %s, %s, %s, %s);
        """
        cursor.execute(query, (nombre, correo, contrasena, telefono, direccion))
        conn.commit()
        return jsonify({'success': True, 'mensaje': 'Cliente registrado con éxito'}), 201
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({'error': f'Error al registrar: {str(e)}'}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

@clientes_bp.route('/login', methods=['POST'])
def login_cliente():
    conn = None
    cursor = None
    try:
        data = request.get_json()
        correo = data.get('correo_electronico')
        contrasena = data.get('contrasena')

        conn = get_connection()
        if conn is None:
            return jsonify({'error': 'Error de conexión local'}), 500
        
        cursor = conn.cursor()
        query = "SELECT id_cliente, nombre FROM clientes WHERE correo_electronico = %s AND contrasena = %s;"
        cursor.execute(query, (correo, contrasena))
        usuario = cursor.fetchone()

        if usuario:
            return jsonify({'id_cliente': usuario[0], 'nombre': usuario[1]}), 200
        else:
            return jsonify({'error': 'Correo o contraseña incorrectos'}), 401
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()