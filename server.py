import socket
import time
import threading

def handleOOB(conn):
    while True:
        data = conn.recv(1024, socket.MSG_OOB);
    if not data:
        with open("log.txt", "w") as f:
            f.write("ERROR: client unresponsive")
    else:
        print("data: " + data);
    time.sleep(15)

def handleClient(data):
    changedData = data + "; data changed"
    return changedData

if __name__ == "__main__":
    serverSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serverSocket.bind("127.0.0.1", 5000)
    serverSocket.listen(5)

    while True:
        conn, addr = serverSocket.accept()
        thread = threading.Thread(target=handleOOB, args=(conn, ))
        thread.daemon = True;
        thread.start()
        data = conn.recv()
        conn.send(handleClient(data).encode())

