import json

from openai import OpenAI

from config.settings import (
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_DEPLOYMENT
)

from models.ai_model import (
    TicketRequest,
    TicketResponse
)

from prompts.ai_prompt import (
    System_Prompt,
    Human_Prompt
)

llm = OpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    base_url=f"{AZURE_OPENAI_ENDPOINT.rstrip('/')}/openai/v1/"
)


def triage_ticket(
    request: TicketRequest
) -> TicketResponse:

    

    user_prompt = Human_Prompt.format(
        ticket_id=request.ticket_id,
        employee_name=request.employee_name,
        department=request.department,
        issue_description=request.issue_description
    )

    

    response = llm.responses.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        instructions=System_Prompt,
        input=user_prompt
    )

    ai_text = response.output_text

    result = json.loads(ai_text)

    return TicketResponse(
        ticket_id=result["ticket_id"],
        category=result["category"],
        priority=result["priority"],
        issue_summary=result["issue_summary"],
        business_impact=result["business_impact"],
        suggested_resolution_steps=result["suggested_resolution_steps"],
        recommended_team=result["recommended_team"],
        escalation_required=result["escalation_required"],
        justification=result["justification"]
    )