from abc import abstractmethod
from typing import Protocol


class UIGeneratorPort(Protocol):
    """Port for UI code generation."""

    @abstractmethod
    async def generate(self, prompt: str) -> str:
        """Generate UI code from prompt."""
        ...
