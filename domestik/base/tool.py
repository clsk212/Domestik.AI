from abc import ABC, abstractmethod
from typing import Any

from domestikia.base.models import ToolResult

class ToolBase(ABC):
    """
    Clase base para herramientas ejecutables por agentes.


    Una tool debe ser una capa fina encima de un servicio.
    La lógica importante debe vivir en services/, no aquí.
    """

    name: str
    description: str

    def __init__(self, name: str, description: str = "") -> None:
        self.name = name
        self.description = description

    @abstractmethod
    def execute(self, **kwargs: Any) -> ToolResult:
        """
        Ejecuta la herramienta con argumentos nombrados.
        """

    def success(
        self,
        data: dict[str, Any] | None = None,
        message: str = "",
    ) -> ToolResult:
        """
        Helper para devolver un resultado correcto.
        """

        return ToolResult(
            success=True,
            data=data or {},
            message=message,
            tool_name=self.name,
        )

    def fail(
        self,
        message: str,
        data: dict[str, Any] | None = None,
    ) -> ToolResult:
        """
        Helper para devolver un error controlado.
        """

        return ToolResult(
            success=False,
            data=data or {},
            message=message,
            tool_name=self.name,
        )

