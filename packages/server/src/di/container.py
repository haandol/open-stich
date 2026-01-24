from adapters.secondary import BedrockUIGenerator
from ports import UIGeneratorPort


class DIContainer:
    """Dependency Injection Container"""

    def __init__(self):
        self._ui_generator: UIGeneratorPort | None = None

    @property
    def ui_generator(self) -> UIGeneratorPort:
        if self._ui_generator is None:
            self._ui_generator = BedrockUIGenerator()
        return self._ui_generator
