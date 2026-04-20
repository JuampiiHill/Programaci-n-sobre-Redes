import socket

HOST = "localhost"
PORT = 5000

#Creamos el socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT)) # Nos conectamos al servidor
    print("Conectado al servidor")

    #Usamos while para poder mandar muchos mensajes sin cortar la conexion
    while True:
        msj = input("Escriba aquí: ") # Creamos un input para que pueda escribir y lo guardamos en msj

        if msj.lower() == "exito": # Condicion, primero pasamos todo lo escriba a miniscula, si es igual a "exito" finalizamos chat
            print("Chat finalizado")
            break
        s.sendall(msj.encode("utf-8")) # Enviamos el mensaje codificado

        respuesta = s.recv(1024).decode("utf-8") # Esperamos una respuesta del servidor, la decodificamos para hacerla legible
        print(f"Servidor: {respuesta}")
