import asyncio

from ..scenarios import TelnetScenario
from .protocol import TelnetServerClientProtocol


class TelnetServer:
    def __init__(self, host: str, port: int, scenario: TelnetScenario):
        self.scenario = scenario
        self.loop = asyncio.get_event_loop()

        coro = self.loop.create_server(
            lambda: TelnetServerClientProtocol(scenario),
            host,
            port
        )
        self.server = self.loop.run_until_complete(coro)

    def run(self):
        print(f"Serving on {self.server.sockets[0].getsockname()}")
        try:
            self.loop.run_forever()
        except KeyboardInterrupt:
            pass

        self.server.close()
        self.loop.run_until_complete(self.server.wait_closed())
        self.loop.close()
