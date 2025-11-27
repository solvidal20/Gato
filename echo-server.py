import socket

HOST = "localhost"
PORT = 5050
BUFFERSIZE = 1024

mi_socket = socket.socket()
mi_socket.bind((HOST, PORT))
mi_socket.listen(1)

conexion, addr = mi_socket.accept()
print("Nueva conexión desde:", addr)

# Enviar primer mensaje para que el cliente sepa que puede jugar
conexion.send(str.encode("INICIO"))

tablero = [[" "]*3 for _ in range(3)]
turno_servidor = False

def validar_tiro(x, y):
    if 0 <= x < 3 and 0 <= y < 3:
        return tablero[x][y] == " "
    return False

def hay_ganador(simbolo):
    for i in range(3):
        if all(tablero[i][j] == simbolo for j in range(3)) or all(tablero[j][i] == simbolo for j in range(3)):
            return True
    if all(tablero[i][i] == simbolo for i in range(3)) or all(tablero[i][2-i] == simbolo for i in range(3)):
        return True
    return False

while True:
    if not turno_servidor:
        conexion.send(str.encode("TU TURNO"))
        coordenada = conexion.recv(BUFFERSIZE).decode('UTF-8')

        try:
            x, y = map(int, coordenada.split(","))
            if validar_tiro(x, y):
                tablero[x][y] = "X"
                conexion.send(str.encode("TIRO CORRECTO"))
                
                if hay_ganador("X"):
                    conexion.send(str.encode("GANASTE"))
                    break
            else:
                conexion.send(str.encode("CASILLA OCUPADA"))
                continue
        except:
            conexion.send(str.encode("TIRO INVALIDO"))
            continue

    # Turno del servidor
    turno_servidor = True
    for i in range(3):
        for j in range(3):
            if tablero[i][j] == " ":
                tablero[i][j] = "O"
                if hay_ganador("O"):
                    conexion.send(str.encode("PERDISTE"))
                    conexion.close()
                    exit()
                turno_servidor = False
                break
        if not turno_servidor:
            break

conexion.close()
