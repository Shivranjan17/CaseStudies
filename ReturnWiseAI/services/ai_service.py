import json

from openai import AzureOpenAI

from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION
)

from prompts.one_shot_prompt import (
    SYSTEM_PROMPT,
    HUMAN_PROMPT
)

from models.request_model import ReturnRequest

from models.analysis_model import ReturnAnalysis

from models.response_model import ReturnResponse


llm = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT,
    api_version=AZURE_OPENAI_API_VERSION
)


def analyze_return_request(
        request:ReturnRequest
) -> ReturnResponse:

    user_prompt = HUMAN_PROMPT.format(
        request_id=request.request_id,
        order_id=request.order_id,
        product_category=request.product_category,
        days_since_delivery=request.days_since_delivery,
        item_price_inr=request.item_price_inr,
        reason=request.reason,
        item_condition=request.item_condition,
        evidence_provided=request.evidence_provided,
        customer_description=request.customer_description
    )

    response = llm.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {
                "role":"system",
                "content":SYSTEM_PROMPT
            },
            {
                "role":"user",
                "content":user_prompt
            }
        ],
        response_format={"type":"json_object"}
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("AI returned empty response")

    result = json.loads(content)

    analysis = ReturnAnalysis(
        issue_category=result["issue_category"],
        urgency=result["urgency"],
        evidence_sufficiency=result["evidence_sufficiency"],
        missing_information=result["missing_information"],
        reasoning_summary=result["reasoning_summary"]
    )

    return ReturnResponse(
        request_id=request.request_id,
        analysis=analysis,
        recommended_next_steps=[
            "Verify order details",
            "Review submitted evidence",
            "Forward case to support agent"
        ],
        human_review_required=True,
        customer_message_draft=
        "Thank you for contacting us. Your request has been received and will be reviewed by our support team."
    )