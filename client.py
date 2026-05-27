import socket
import threading
import time
''''
1. Napiši program gde klijent šalje regularne podatke serveru (npr. korisničke unose), 
 ali svakih 10 sekundi šalje i OOB poruku tipa "HEARTBEAT". 
 Ako server ne primi "HEARTBEAT" u roku od 15 sekundi 
  beleži "ERROR: Client unresponsive" u log fajl.
'''

def handleInput(clientSocket):
    while True:
        inputUser = input("posaljite poruku serveru")

        if(inputUser.lower() == "exit"):
            break

        clientSocket.send(inputUser.encode())
        data = clientSocket.recv(1024).decode()
        print(data)

def OOB(clientSocket):
    while True:
        time.sleep(10)
        clientSocket.send(b"HEARTBEAT", socket.MSG_OOB)



if __name__ == '__main__':
    clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    clientSocket.connect("127.0.0.1", 5000)
    thread = threading.Thread(target=OOB, args=(clientSocket,))
    thread.daemon = True
    thread.start()
    handleInput(clientSocket)

    clientSocket.close()