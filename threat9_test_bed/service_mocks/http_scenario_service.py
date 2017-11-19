import logging

from ..app import app
from ..scenarios import HttpScenario
from .base_http_service import BaseHttpService

logger = logging.getLogger(__name__)


class HttpScenarioService(BaseHttpService):
    def __init__(self, host: str, port: int, scenario: HttpScenario):
        app.config.update(SCENARIO=scenario)
        super().__init__(host, port, app)
