from fastapi import FastAPI

from models.ai_model import (
    TicketRequest,
    TicketResponse
)

from services.llm_service import triage_ticket

app = FastAPI(
    title="Customer Support Ticket Triage AI",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Customer Support Ticket Triage API Running"
    }


@app.post(
    "/api/v1/triage-ticket",
    response_model=TicketResponse
)
def analyze_ticket(
        request: TicketRequest
):

    result = triage_ticket(request)

    return result