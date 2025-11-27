import socket

HOST = "172.100.95.211"  # Dirección IP del servidor
PORT = 5050
BUFFERSIZE = 1024

try:
    mi_socket = socket.socket()
    mi_socket.connect((HOST, PORT))

    # Recibir dificultad del servidor
    dificultad = mi_socket.recv(BUFFERSIZE).decode('UTF-8')
    print(dificultad)

    while True:
        mensaje = mi_socket.recv(BUFFERSIZE).decode('UTF-8')
        print(mensaje)

        if mensaje in ["GANASTE", "PERDISTE", "EMPATE"]:
            break

        if mensaje == "TU TURNO":
            coordenada = input("Ingresa tu tiro (x,y): ")
            mi_socket.send(str.encode(coordenada))
        else:
            print("Mensaje recibido:", mensaje)

except ConnectionResetError:
    print("Error: La conexión con el servidor se ha perdido.")
except Exception as e:
    print(f"Error: {e}")
finally:
    mi_socket.close()