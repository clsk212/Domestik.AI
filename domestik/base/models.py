from datetime import datetime
from typing import Any, Literal
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field

class ModelBase(BaseModel):
    """
    Clase base para todos los modelos Pydantic del proyecto.
    Centraliza configuración común para que todos los modelos se comporten igual.
    """

    model_config = ConfigDict(
        extra="forbid",
        validate_assignment=True,
        arbitrary_types_allowed=True,
        str_strip_whitespace=True,
    )

class UserMessage(ModelBase):
    """
    Mensaje recibido desde cualquier interfaz: CLI, Telegram, WhatsApp, etc.
    """
    id: str = Field(default_factory=lambda: str(uuid4()))
    user_id: str
    household_id: str = "default"
    text: str
    channel: Literal["cli", "telegram", "whatsapp"] = "cli"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    metadata: dict[str, Any] = Field(default_factory=dict)

class AgentTask(ModelBase):
    """
    Tarea estructurada que el Manager puede asignar a un agente.

    
    Ejemplo:
    {
        "agent_name": "shopping",
        "action": "add_item",
        "arguments": {"name": "leche", "quantity": 1}
    }
    """

    agent_name: str
    action: str
    arguments: dict[str, Any] = Field(default_factory=dict)


class AgentResult(ModelBase):
    """
    Resultado estándar devuelto por cualquier agente.
    """

    success: bool
    message: str
    data: dict[str, Any] = Field(default_factory=dict)
    handled_by: str | None = None


class ToolResult(ModelBase):
    """
    Resultado estándar devuelto por cualquier herramienta.
    """


    success: bool
    data: dict[str, Any] = Field(default_factory=dict)
    message: str = ""
    tool_name: str | None = None


class AgentContext(ModelBase):
    """
    Contexto útil para que los agentes decidan mejor.

    Aquí más adelante puedes meter:
    - usuarios del hogar
    - preferencias
    - historial reciente
    - zona horaria
    - conocimiento estable
    """

    user_id: str
    household_id: str = "default"
    timezone: str = "Europe/Madrid"
    recent_messages: list[UserMessage] = Field(default_factory=list)
    knowledge: dict[str, Any] = Field(default_factory=dict)
    metadata: dict[str, Any] = Field(default_factory=dict)

