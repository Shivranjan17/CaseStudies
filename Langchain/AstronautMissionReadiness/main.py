from fastapi import FastAPI

from models.ai_model import (
    AstronautRequest,
    AstronautResponse
)

from services.llm_service import (
    analyze_astronaut
)


app = FastAPI(
    title="Astronaut Mission Readiness AI Assistant"
)


@app.get("/")
def home():

    return {
        "message":
        "Astronaut Mission Readiness AI Assistant"
    }


@app.post(
    "/api/v1/mission-readiness",
    response_model=AstronautResponse
)
def mission_readiness(
    request: AstronautRequest
):

    return analyze_astronaut(request)