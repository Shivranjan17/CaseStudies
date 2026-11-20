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

from models.analysis_model import (
    LearnerProgressAnalysis
)

from models.request_model import (
    LearnerProgressRequest
)

from models.response_model import (
    LearnerProgressResponse
)


llm = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT,
    api_version=AZURE_OPENAI_API_VERSION
)


def analyze_progress(
        request: LearnerProgressRequest
):

    if request.assignments_completed > request.assignments_assigned:

        raise ValueError(
            "Assignments completed cannot be greater than assignments assigned"
        )

    if request.assignments_assigned == 0:

        completion_percentage = 0

    else:

        completion_percentage = round(
            (
                request.assignments_completed
                /
                request.assignments_assigned
            ) * 100,
            2
        )

    user_prompt = HUMAN_PROMPT.format(
        learner_id=request.learner_id,
        learner_name=request.learner_name,
        training_program=request.training_program,
        topics_completed=request.topics_completed,
        completion_percentage=completion_percentage,
        attendance_percentage=request.attendance_percentage,
        coding_assessment_score=request.coding_assessment_score,
        trainer_feedback=request.trainer_feedback
    )

    response = llm.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        response_format={"type": "json_object"}
    )

    content = response.choices[0].message.content

    if not content:

        raise ValueError(
            "AI returned empty response"
        )

    result = json.loads(content)

    analysis = LearnerProgressAnalysis(
        completion_percentage=result["completion_percentage"],
        learning_level=result["learning_level"],
        strong_topics=result["strong_topics"],
        weak_topics=result["weak_topics"],
        readiness_score=result["readiness_score"],
        improvement_priority=result["improvement_priority"]
    )

    return LearnerProgressResponse(
        learner_id=request.learner_id,
        learner_name=request.learner_name,
        analysis=analysis,
        recommended_practice=result["recommended_practice"],
        next_learning_plan=result["next_learning_plan"],
        trainer_recommendation=result["trainer_recommendation"],
        ai_summary=result["ai_summary"]
    )