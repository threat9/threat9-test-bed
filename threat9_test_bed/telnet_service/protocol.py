import asyncio

from faker import Faker

faker = Faker()


def authorized(func):
    def _wrapper(self, data):
        message = data.decode().strip()
        if not self.authorized:
            if not self.login:
                self.login = message
                self.transport.write(b"Password: ")
                return
            else:
                self.password = message

            if (self.login, self.password) in self.creds:
                self.authorized = True
                self.transport.write(f"{self.login}@target:~$ ".encode())
            else:
                self.transport.write(b"\r\nLogin incorrect\r\ntarget login: ")
                self.login = None
                self.password = None
            return
        else:
            func(self, data)

    return _wrapper


class TelnetServerClientProtocol(asyncio.Protocol):
    def __init__(self):
        self.transport = None
        self.remote_address = None

        self.login = None
        self.password = None
        self.authorized = False

        self.creds = (
            ("admin", "admin"),
            ("kocia", "dupa"),
        )

    @property
    def prompt(self):
        return f"{self.login}@target:~$ "

    def connection_made(self, transport):
        self.remote_address = transport.get_extra_info('peername')
        self.transport = transport
        self.transport.write(b"Login: ")
        print(f"Connection from {self.remote_address}")

    @authorized
    def data_received(self, data):
        print(f'{self.remote_address} send: {data}')
        self.transport.write(
            f"{faker.paragraph(variable_nb_sentences=True)}\r\n"
            f"{self.prompt}".encode()
        )
