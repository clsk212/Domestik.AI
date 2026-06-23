from abc import ABC, abstractmethod

from domestikia.base.models import AgentContext, AgentResult, AgentTask, UserMessage

class AgentBase(ABC):
    """
    Clase base para todos los agentes internos de DomestikIA.


    Un agente representa una capacidad del sistema:
    - compras
    - tareas
    - recordatorios
    - calendario
    - conocimiento
    - manager
    """

    name: str
    description: str

    def __init__(self, name: str, description: str = "") -> None:
        self.name = name
        self.description = description

    @abstractmethod
    def handle(
        self,
        message: UserMessage,
        context: AgentContext,
        task: AgentTask | None = None,
    ) -> AgentResult:
        """
        Procesa un mensaje de usuario o una tarea estructurada.

        El ManagerAgent normalmente recibirá el mensaje original.
        Los agentes especializados normalmente recibirán una AgentTask.
        """

    def can_handle(self, task: AgentTask) -> bool:
        """
        Indica si este agente puede encargarse de una tarea.
        """

        return task.agent_name == self.name

    def success(
        self,
        message: str,
        data: dict | None = None,
    ) -> AgentResult:
        """
        Helper para devolver resultados correctos de forma consistente.
        """

        return AgentResult(
            success=True,
            message=message,
            data=data or {},
            handled_by=self.name,
        )

    def fail(
        self,
        message: str,
        data: dict | None = None,
    ) -> AgentResult:
        """
        Helper para devolver errores controlados de forma consistente.
        """

        return AgentResult(
            success=False,
            message=message,
            data=data or {},
            handled_by=self.name,
        )

