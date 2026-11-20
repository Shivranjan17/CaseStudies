import json

from openai import OpenAI

from config.settings import (
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_DEPLOYMENT
)

from models.ai_model import (
    EmployeeRequest,
    EmployeeResponse
)

from prompts.ai_prompt import (
    System_Prompt,
    Human_Prompt
)


llm = OpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    base_url=f"{AZURE_OPENAI_ENDPOINT.rstrip('/')}/openai/v1/"
)


def analyze_employee(
    request: EmployeeRequest
) -> EmployeeResponse:

    user_prompt = Human_Prompt.format(
        employee_name=request.employee_name,
        reviewer_name=request.reviewer_name,
        project_name=request.project_name,
        performance_rating=request.performance_rating,
        feedback=request.feedback
    )

    response = llm.responses.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        instructions=System_Prompt,
        input=user_prompt
    )

    ai_text = response.output_text

    result = json.loads(ai_text)

    return EmployeeResponse(
        employee_name=result["employee_name"],
        sentiment=result["sentiment"],
        performance_level=result["performance_level"],
        strengths=result["strengths"],
        improvement_areas=result["improvement_areas"],
        development_recommendations=result["development_recommendations"],
        overall_summary=result["overall_summary"],
        suggested_action=result["suggested_action"]
    )
