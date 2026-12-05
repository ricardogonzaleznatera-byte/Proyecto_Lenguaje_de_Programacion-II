# Traductor y Adaptador de Tono Corporativo

Microservicio hecho con **FastAPI** que transforma mensajes informales o mal
redactados en correos profesionales (o al reves), en espanol o ingles, usando
un modelo de IA real.

## Endpoints

| Metodo | Ruta | Descripcion |
|--------|------|-------------|
| GET | `/health` | Comprueba que el servicio esta vivo |
| POST | `/adapt-tone` | Devuelve el resultado en JSON (`subject`, `body`) |
| POST | `/adapt-tone/text` | Devuelve el correo como texto plano |

Documentacion interactiva: `http://localhost:8000/docs`

### Ejemplo de peticion

```json
{
  "message": "oye jefe, no voy a llegar hoy, se me danio el carro",
  "direction": "informal_to_corporate",
  "target_language": "en",
  "recipient": "mi jefe"
}
```

- `direction`: `informal_to_corporate` o `corporate_to_informal`
- `target_language`: `es` o `en`
- `recipient`: opcional

## Configuracion

1. Copia la plantilla: `cp .env.example .env` (Windows: `copy .env.example .env`)
2. Edita `.env` con tu clave de API, la URL base y el modelo (sin comillas).
3. El archivo `.env` esta en `.gitignore`: **nunca se sube al repositorio**.

## Ejecutar con Docker

```bash
docker build -t tono-corporativo .
docker run --rm -p 8000:8000 --env-file .env tono-corporativo
```

## Ejecutar sin Docker

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Estructura

```
app/
  main.py         # endpoints de FastAPI
  ai_service.py   # conexion con la IA, reintentos y modelo de respaldo
  schemas.py      # modelos de entrada y salida
Dockerfile
requirements.txt
.env.example
```
## Interfaz 

interfaz web está en http://localhost:8000/

## Integrantes

- Ricardo González CI: 31.624.743
- Orisvert Brito CI: 30.653.148
- Humberto González CI: 30.524.873
- Dougliegnis Darthenay CI: 32.600.661
- Jesús Marín CI: 32.544.639
