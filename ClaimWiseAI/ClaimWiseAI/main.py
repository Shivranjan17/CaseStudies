from fastapi import FastAPI

from models.claim_request import (
    ClaimRequest
)

from services.claim_calculator import (
    calculate_claim
)

from services.ai_claim_service import (
    generate_claim_explanation
)

app = FastAPI(
    title="ClaimWise AI"
)


@app.get(
    "/api/claims/health"
)
def health():

    return {
        "status": "healthy"
    }


@app.get(
    "/api/claims/rules"
)
def rules():

    return {

        "depreciation": {
            "0-2 Years": "5%",
            "3-5 Years": "15%",
            "6+ Years": "30%"
        },

        "deductible":
            2000,

        "premium_benefit":
            "10% deductible reduction",

        "inspection_fee":
            1000,

        "gst":
            "18%",

        "coverage_cap":
            300000
    }


@app.post(
    "/api/claims/calculate"
)
def calculate(
        request:
        ClaimRequest
):

    return calculate_claim(
        request
    )


@app.post(
    "/api/claims/analyze"
)
def analyze(
        request:
        ClaimRequest
):

    result = calculate_claim(
        request
    )

    explanation = (
        generate_claim_explanation(
            request.customer_name,
            result
        )
    )

    result[
        "ai_explanation"
    ] = explanation

    return result


@app.post(
    "/api/claims/compare"
)
def compare(
        request:
        ClaimRequest
):

    regular_request = (
        request.model_copy()
    )

    regular_request.customer_category = (
        "Regular"
    )

    premium_request = (
        request.model_copy()
    )

    premium_request.customer_category = (
        "Premium"
    )

    return {

        "regular":
            calculate_claim(
                regular_request
            ),

        "premium":
            calculate_claim(
                premium_request
            )
    }