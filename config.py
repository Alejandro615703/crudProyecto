import psycopg2

def get_connection():
    try:
        return psycopg2.connect(
            host="127.0.0.1",
            database="tienda_online",
            user="proy2",
            password="8888",
            port="5432"
        )
    except Exception as e:
        print(f"\n [ERROR DE CONEXIÓN LOCAL]: {e}\n")
        return None