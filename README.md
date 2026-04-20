Chat Cliente-Servidor con Sockets y SQLite

Esta PFO consiste en la implementación de un chat utilizando el modelo cliente-servidor en Python.

El servidor recibe mensajes de un cliente, los almancena en una base de datos SQLite y responde confirmando recepción

Estructura
server.py Inicializa el servidor y gestiona conexiones
client.py Cliente que envía mensajes al servidor
handler.py Maneja la logica de comunicacion con el cliente
db.py Manejo de base de datos SQLite

Para ejecutar el servidor en una terminal escribir
    python server.py

Para ejecutar el cliente en otra terminal escribir
    python client.py

Escribir mensajes en el cliente, el servidor los recibe, los guarda en la base de datos y responde.
Para finalizar la conexion escribir "exito"

Se creará automanticamente una archivo chat.db
Tiene la tabla mensajes (id - contenido - fecha_envio - ip_cliente)

PFO realizado como parte de formación en desarrollo de software