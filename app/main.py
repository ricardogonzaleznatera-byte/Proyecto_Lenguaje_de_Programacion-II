from fastapi import FastAPI

from app.schemas import ToneRequest, ToneResponse

app = FastAPI(
    title="Traductor y Adaptador de Tono Corporativo",
    description="Microservicio que transforma mensajes informales en correos profesionales.",
    version="0.1.0",
)


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/adapt-tone", response_model=ToneResponse)
async def adapt_tone(request: ToneRequest):
    # Endpoint TEMPORAL: aún no usa IA, solo devuelve datos de prueba.
    return ToneResponse(
        subject="(asunto de prueba)",
        body=f"Mensaje recibido: {request.message}",
        direction=request.direction,
        target_language=request.target_language,
    )