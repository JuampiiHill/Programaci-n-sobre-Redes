import sqlite3

#Función para crear o conectar a la base de datos
def conectar_db():
    try:
        conn = sqlite3.connect("chat.db")   # Abrimos o creamos la db 
        cursor = conn.cursor() # Creamos cursos para poder ejecutar sql
        return conn, cursor
    except Exception as e:
        print(f"Error al conectarse a la base de datos {e}")
        return None, None

# Funcion para crear la tabla en la db
def crear_tabla(cursor):
    try:
        cursor.execute("""
    CREATE TABLE IF NOT EXISTS mensajes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    contenido TEXT,
                    fecha_envio TEXT,
                    ip_cliente TEXT
                    )
                    """)
    except Exception as e:
        print(f"Error al crear tabla {e}")
        return None, None
    
# Función para guardar los mensajes en la tabla
def guardar_mensaje(cursor, conn, contenido, fecha_envio, ip_cliente):
    if not contenido: # Si el mensaje es vació o se cierra la conexión sale
        return
    
    try:
        cursor.execute("""
    INSERT INTO mensajes (contenido,fecha_envio, ip_cliente)
                    VALUES (?, ?, ?)
                    """, (contenido, fecha_envio, ip_cliente))
        conn.commit() # Con commit guardamos los cambios, como en github
    
    except Exception as e:
        print(f"Error al guardar mensaje en la base de datos {e}")


