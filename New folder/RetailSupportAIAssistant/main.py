from fastapi import FastAPI

from services.llm_service import customer_response

from models.retail_model import (
    CustomerRequest,
    CustomerResponse
)

app = FastAPI(
    title="Retail Support AI Assistant"
)


@app.post(
    "/api/v1/response",
    response_model=CustomerResponse
)
def analysis(request: CustomerRequest):

    return customer_response(request)