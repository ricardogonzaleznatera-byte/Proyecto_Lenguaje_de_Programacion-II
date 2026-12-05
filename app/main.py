from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, PlainTextResponse

from app import ai_service
from app.schemas import Language, ToneRequest, ToneResponse

app = FastAPI(
    title="Traductor y Adaptador de Tono Corporativo",
    description="Microservicio que transforma mensajes informales en correos profesionales.",
    version="0.3.0",
)


STATIC_DIR = Path(__file__).parent / "static"


@app.get("/", include_in_schema=False)
async def index():
    return FileResponse(STATIC_DIR / "index.html")


async def run_adaptation(request: ToneRequest) -> ToneResponse:
    try:
        return await ai_service.adapt_tone(request)
    except ai_service.AIServiceError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/adapt-tone", response_model=ToneResponse)
async def adapt_tone(request: ToneRequest):
    return await run_adaptation(request)


@app.post("/adapt-tone/text", response_class=PlainTextResponse)
async def adapt_tone_text(request: ToneRequest):
    result = await run_adaptation(request)
    label = "Asunto" if result.target_language == Language.ES else "Subject"
    return f"{label}: {result.subject}\n\n{result.body}"