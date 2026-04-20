from datetime import datetime # Para obtener fecha actual
from db import guardar_mensaje  

# Función que permite manejar el cliente
def cliente(conn, addr, cursor, conn_db):
    print(f"Conectado desde: {addr}") # Mostramos ip del cliente

    try:
        while True:
            data = conn.recv(1024) # Recibimos datos del cleinte (bytes, un maximo de 1024)

            if not data: # Si no hay nada en data cerramos conexion
                break

            mensaje = data.decode("utf-8")  # Decodificamos los bytes recibidos para que sean legibles

            if mensaje.lower() == "exito": #Condición: Si el mensaje es "exito" salimos
                break

            print(f"{addr}: {mensaje}") # Imprimimos el mensaje en la consola

            fecha = datetime.now() # Tomamos la fecha en la que recibimos el mensaje
            ip = addr[0] # Tomamos los datos del cliente (ip)

            guardar_mensaje(cursor, conn_db, mensaje, fecha, ip) # Llamamos a la funcion creada en el archivo db para guardar el mesanje en la db

            # Respondemos al cliente
            respuesta = f"Mensaje recibido: {fecha}"
            conn.sendall(respuesta.encode("utf-8"))
            
    except Exception as e:
        print(f"Error {e}")

    finally:
        print("Conexión cerrada")
        conn.close()