# Importamos las librerías y funciones necesarias
import socket
from db import conectar_db, crear_tabla
from handler import cliente

# Configuración del servidor
HOST = "localhost"
PORT = 5000

conn_db, cursor = conectar_db() # Nos conectamos a la base de datos o si no existe la creamos

# Validamos la conexion a la db
if conn_db is None:
    print("No se pudo iniciar la db")
    exit()

crear_tabla(cursor) # Llamamos a la funcion para crear un tabla

try:
    # Creamos el socket del servidor (AF_INET para direcciones IPv4 y SOCK_STRAM para TCP no perder datos)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

        try:
            s.bind((HOST, PORT))    # Asociamos el socket a una IP y puerto
        except Exception as e:
            print(f"Error al hacer bind {e}")
            exit()
            
        s.listen() # Ponemos a escuchar el servidor
        print("Server escuchando")

        conn, addr = s.accept() #Esperamos a que el cliente se coencte

        with conn:
            cliente(conn, addr, cursor, conn_db) # Llamamos a la funcion que maneja el cliente, delegamos la logica al archivo handler
            
except Exception as e:
    print(f"Error {e}")

finally:
    if conn_db:
        conn_db.close() # Cerramos la conexion