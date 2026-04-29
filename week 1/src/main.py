from fastapi import FastAPI
from typing import Dict, Any

app = FastAPI(title="Taxi Cooperative API")

# RF-01
@app.get("/")
async def root() -> Dict[str, str]:
    return {
        "name": "Taxi Cooperative API",
        "version": "1.0.0",
        "domain": "taxi-cooperative"
    }

# RF-02
@app.get("/driver/{name}")
async def welcome(name: str, language: str = "es") -> Dict[str, str]:

    if language == "es":
        message = f"¡Bienvenido a la cooperativa de taxis, {name}!"
    elif language == "en":
        message = f"Welcome to the taxi cooperative, {name}!"
    elif language == "fr":
        message = f"Bienvenue à la coopérative de taxis, {name}!"
    else:
        message = f"Hola {name}"

    return {"message": message}

# RF-03
@app.get("/trip/{identifier}/info")
async def trip_info(identifier: str, detail_level: str = "basic") -> Dict[str, Any]:

    basic_info = {
        "trip_id": identifier,
        "driver": "Carlos Pérez",
        "status": "completed",
        "fare": 15000
    }

    if detail_level == "full":
        basic_info.update({
            "vehicle": "Toyota Corolla",
            "distance_km": 8.5,
            "start_location": "Centro",
            "end_location": "Aeropuerto",
            "payment_method": "cash"
        })

    return basic_info

# RF-04
@app.get("/service/schedule")
async def schedule(hour: int) -> Dict[str, Any]:

    if 6 <= hour <= 11:
        return {
            "message": "Turno de mañana - Alta demanda",
            "available": ["viajes urbanos", "trabajo"]
        }
    elif 12 <= hour <= 17:
        return {
            "message": "Turno de tarde - Servicio continuo",
            "available": ["viajes largos", "empresarial"]
        }
    else:
        return {
            "message": "Turno nocturno - Servicio limitado",
            "available": ["aeropuerto", "nocturnos"]
        }

# RF-05
@app.get("/health")
async def health() -> Dict[str, str]:
    return {
        "status": "healthy",
        "domain": "taxi-cooperative"
    }