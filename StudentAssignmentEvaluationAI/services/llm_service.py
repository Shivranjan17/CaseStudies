import json

from openai import OpenAI

from config.settings import (
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_DEPLOYMENT
)

from models.ai_model import (
    AssignmentRequest,
    AssignmentResponse
)

from prompts.ai_prompt import (
    System_Prompt,
    Human_Prompt
)


llm = OpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    base_url=f"{AZURE_OPENAI_ENDPOINT.rstrip('/')}/openai/v1/"
)


def evaluate_assignment(
    request: AssignmentRequest
) -> AssignmentResponse:

    user_prompt = Human_Prompt.format(
        student_name=request.student_name,
        course_name=request.course_name,
        assignment_title=request.assignment_title,
        assignment_description=request.assignment_description,
        evaluation_criteria=", ".join(request.evaluation_criteria)
    )

    response = llm.responses.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        instructions=System_Prompt,
        input=user_prompt
    )

    ai_text = response.output_text

    result = json.loads(ai_text)

    return AssignmentResponse(
        student_name=result["student_name"],
        overall_assessment=result["overall_assessment"],
        demonstrated_skills=result["demonstrated_skills"],
        gaps_or_missing_evidence=result["gaps_or_missing_evidence"],
        improvement_suggestions=result["improvement_suggestions"],
        next_practice_tasks=result["next_practice_tasks"],
        feedback_summary=result["feedback_summary"]
    )