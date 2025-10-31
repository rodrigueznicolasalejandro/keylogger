import socket

HOST = '0.0.0.0'  # escucha en todas las interfaces
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(1)
    print(f"Servidor escuchando en {HOST}:{PORT}")
    conn, addr = s.accept()
    with conn:
        print(f"Conectado desde {addr}")
        while True:
            data = conn.recv(1024)
            if not data:
                break
            mensaje = data.decode('utf-8')
            print(f"[{addr}] {mensaje}")
