from socket import *
import threading
import json



def service(socket):
    while True:
        request = socket.recv(1024).decode().strip()
        if request == 'exit':
            break
        print(f'Received message: {request}')
        requestParts = request.split()
        # TODO check if requestParts has at least 2 elements
        if (requestParts[0] == 'echo'):
            response =  requestParts[1]
        elif (requestParts[0] == 'reverse'):
            response = requestParts[1][::-1] # reverse string
        elif (requestParts[0] == 'upper'):
            response = requestParts[1].upper()
        elif (requestParts[0] == 'lower'):
            response = requestParts[1].lower()
        elif (requestParts[0] == 'capitalize'):
            response = requestParts[1].capitalize()
        elif (requestParts[0] == 'double'):
            response = requestParts[1] * 2
        elif (requestParts[0] == 'add'):
            num1 = float(requestParts[1])
            num2 = float(requestParts[2])
            response = str(num1 + num2)                
        else:
            response = 'Unknown command'    
        socket.send(response.encode())
        print(f'Sent back: {response}')
    socket.close()  

def calculateService(socket):
    while True:
        request = socket.recv(1024).decode().strip()
        if request == 'exit':
            break
        print(f'Received mess: {request}')
        requestParts = request.split()
        command = requestParts[0]
        # TODO check if requestParts has at least 3 elements
        # TODO check if requestParts[1] and requestParts[2] are numbers
        if (command == 'add'):
            # add 5 2
            num1 = float(requestParts[1])
            num2 = float(requestParts[2])
            response = str(num1 + num2)                
        elif (command == 'subtract'):
            # subtract 5 2
            num1 = float(requestParts[1])
            num2 = float(requestParts[2])
            response = str(num1 - num2)                
        elif (command == 'multiply'):
            # multiply 5 2
            num1 = float(requestParts[1])
            num2 = float(requestParts[2])
            response = str(num1 * num2)                
        elif (command == 'divide'):
            # divide 5 2
            num1 = float(requestParts[1])
            num2 = float(requestParts[2])
            response = str(num1 / num2)                
        else:
            response = f"Unknown command: {command}"  
        socket.send(response.encode())
        print(f'Sent back: {response}')
    socket.close()

def calculateServiceLongDialog(socket):
    while True:
        command = socket.recv(1024).decode().strip()
        print(f'Received command: {command}')
        if command == 'exit':
            break
        if command not in ['add', 'subtract', 'multiply', 'divide']:
            response = f"Unknown command: {command}"  
            socket.send(response.encode())
            print(f'Sent back: {response}')
            continue
        socket.send(b'Send the first number: ')
        num1Str = socket.recv(1024).decode().strip()
        print(f'Received num1: {num1Str}')
        socket.send(b'Send the second number: ')
        num2Str = socket.recv(1024).decode().strip()    
        try:
            num1 = float(num1Str)
            num2 = float(num2Str)
            if (command == 'add'):
                response = str(num1 + num2)                
            elif (command == 'subtract'):
                response = str(num1 - num2)                
            elif (command == 'multiply'):
                response = str(num1 * num2)                
            elif (command == 'divide'):
                response = str(num1 / num2)                
            else:
                response = f"Unknown command: {command}"  
        except ValueError:
            response = "Error: Please provide two numbers."
        socket.send(response.encode())
        print(f'Sent back: {response}')
    socket.close()

def calculateJSONService(socket):   
    #{"command": "add", "number1": 5, "number2": 2}
    request = socket.recv(1024).decode().strip()
    print(f'Received mess: {request}')
    dictRequest = json.loads(request) 
    # TODO check if valid json, JSONDecodeError
    # TODO check if dictRequest has keys command, number1, number2
    if (dictRequest['command'] == 'add'):
        result = dictRequest['number1'] + dictRequest['number2']
    elif (dictRequest['command'] == 'subtract'):
        result = dictRequest['number1'] - dictRequest['number2']
    elif (dictRequest['command'] == 'multiply'):
        result = dictRequest['number1'] * dictRequest['number2']
    elif (dictRequest['command'] == 'divide'):
        result = dictRequest['number1'] / dictRequest['number2']
    else:
        result = 'Unknown command: ' + dictRequest['command']
    print(f'Result: {result}')
    response = json.dumps({'result': result})
    socket.send(response.encode('utf-8'))
    socket.close()

# computer networks TCPServer.py, page 193-194
serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)  
print('The server is ready to receive')
while True:
    connectionSocket, addr = serverSocket.accept()
    print(f'Connection established with {addr}')
    threading.Thread(target=calculateServiceLongDialog, args=(connectionSocket,)).start()
    # service(connectionSocket)
    #message = connectionSocket.recv(1024).decode()
    #print(f'Received message: {message}')
    #connectionSocket.send(message.encode())
    #print(f'Sent back: {message}')
    #connectionSocket.close()