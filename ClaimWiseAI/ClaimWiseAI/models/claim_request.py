from pydantic import BaseModel, Field
from typing import Literal


class ClaimRequest(BaseModel):

    customer_name: str

    customer_category: Literal[
        "Regular",
        "Premium"
    ]

    policy_number: str

    vehicle_age_years: int = Field(
        ge=0
    )

    claimed_repair_cost: float = Field(
        ge=5000,
        le=1000000
    )

    coverage_limit: float = Field(
        gt=0
    )

    next_renewal_base_premium: float = Field(
        gt=0
    )

    claim_filed: bool