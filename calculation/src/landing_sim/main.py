from application import simulation_runner
from test.air_test import test_air
from adapters import socket


def main():
    server = socket.TCPServerSocket()
    server.create_server_socket()
    try:
        server.accept_client_connection()
        server.receive_parameters()
        server.send_data()
    finally:
        server.close_sockets()

if __name__ == "__main__":
    main()
