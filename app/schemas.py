from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class Direction(str, Enum):
    INFORMAL_TO_CORPORATE = "informal_to_corporate"
    CORPORATE_TO_INFORMAL = "corporate_to_informal"


class Language(str, Enum):
    ES = "es"
    EN = "en"


class ToneRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    message: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Mensaje original que se quiere transformar.",
        examples=["oye jefe, no voy a llegar hoy, se me dañó el carro"],
    )
    direction: Direction = Field(
        default=Direction.INFORMAL_TO_CORPORATE,
        description="Sentido de la transformación.",
    )
    target_language: Language = Field(
        default=Language.ES,
        description="Idioma del mensaje de salida.",
    )
    recipient: str | None = Field(
        default=None,
        max_length=100,
        description="Destinatario (opcional), por ejemplo: 'gerente de RR.HH.'.",
    )


class ToneResponse(BaseModel):
    subject: str = Field(..., description="Asunto del correo generado.")
    body: str = Field(..., description="Cuerpo del mensaje transformado.")
    direction: Direction
    target_language: Language