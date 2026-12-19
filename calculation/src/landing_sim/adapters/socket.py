import socket

class TCPServerSocket:
    def __init__(self):
        self._server_ip: str = 'localhost'                          # server socket ip address
        self._server_port: int = 11111                              # server socket port
        self._server_socket: socket.socket | None = None            # server socket
        self._num_of_clients: int = 1                               # Number of clients the server accepts
        self._client_socket: socket.socket | None = None            # client connection / client socket (C# process)
        self._client_socket_info: tuple[str, int] | None = None     # ip address and port of the client
        self._client_data_size: int = 1024                          # receive up to 1024 bytes of data

    # ----- This method creates a socket (IPv4 / TCP) -----
    # This socket acts as the host listening on port: '11111', whilst the C# socket acts as the client.
    def create_server_socket(self):
        # --- Create socket object ---
        # socket.socket(family, type) -> creates a socket object
        # socket.AF_INET -> IPv4 Socket
        # socket.SOCK_STREAM -> TCP Socket
        self._server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # --- Object validation ---
        if not self._server_socket:
            print("ERROR: Method aborted -> Server socket could not be created!") # Error message
            return

        # --- Configure socket options ---
        # socket.setsockopt(level, option, value) -> set socket options
        # socket.SOL_SOCKET -> general socket level options
        # socket.SO_REUSEADDR -> allows to bind to the same address even if the connection is still being cleaned up
        # 1 -> boolean value for true
        self._server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        # assigning the ip and port to the server socket
        self._server_socket.bind((self._server_ip, self._server_port))
        # socket is ready to accept 1 incoming connection
        self._server_socket.listen(self._num_of_clients)
        print("INFO: Server Started") # Log message

    # ----- This method lets the client connect to the server -----
    def accept_client_connection(self):
        # --- Object validation ---
        if not self._server_socket:
            print("ERROR: Method aborted -> Server socket is None!") # Error message
            return

        print("INFO: Server socket is ready to accept connections") # Log message
        # when a client tries to connect, the socket accepts the connection
        # _client_socket -> socket that represents the actual connection channel between the python server and c# client
        # _client_socket_info -> tuple containing the IPv4 address and port
        self._client_socket, self._client_socket_info = self._server_socket.accept()
        print("INFO: Server socket connected by: ", self._client_socket_info)  # Log message

    # ----- This method receives the parameters send by the C# Client -----
    # The raw data is returned as 'bytes'
    def receive_parameters(self) -> bytes | None:
        # --- Object validation ---
        if not self._server_socket or not self._client_socket:
            print("ERROR: Method aborted -> Server socket or Client socket is None!") # Error message
            return None

        print("INFO: Server socket ready to receive parameters") # Log message
        data = self._client_socket.recv(self._client_data_size) # receive up to client_data_size bytes of data
        if not data:  # client has closed the sending connection
            return None
        print("INFO: From connected user: " + data.decode())  # Log message
        return data

    # ----- This method sends the simulation data to the C# Client -----
    def send_data(self):
        # --- Object validation ---
        if not self._server_socket or not self._client_socket:
            return
        # noinspection PyTypeChecker
        # the upper comment is needed to supress a buggy warning
        self._client_socket.send('Hello from Server'.encode())

    # ----- This method closes the sockets -----
    def close_sockets(self):
        if self._server_socket:
            self._server_socket.close()
        if self._client_socket:
            self._client_socket.close()