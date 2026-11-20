from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION
)

from models.ai_model import (
    AstronautRequest,
    AstronautResponse
)

from prompts.ai_prompt import (
    SYSTEMPROMPT,
    HUMANPROMPT
)

from services.eligibility_service import (
    evaluate_astronaut
)

from langchain_openai import AzureChatOpenAI

from langchain_core.prompts import (
    ChatPromptTemplate
)


llm = AzureChatOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT,
    api_version=AZURE_OPENAI_API_VERSION
)


prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            SYSTEMPROMPT
        ),
        (
            "human",
            HUMANPROMPT
        )
    ]
)

chain = prompt | llm

def analyze_astronaut(
    request: AstronautRequest
) -> AstronautResponse:

    analysis = evaluate_astronaut(request)

    readiness_status = (
        "READY"
        if len(analysis.failed_checks) == 0
        else "NOT_READY"
    )

    try:

        result = chain.invoke(
            {
                "astronaut_name":
                request.astronaut_name,

                "mission_type":
                request.mission_type,

                "readiness_status":
                readiness_status,

                "age_eligible":
                analysis.age_eligible,

                "training_eligible":
                analysis.training_eligible,

                "medical_eligible":
                analysis.medical_eligible,

                "experience_eligible":
                analysis.experience_eligible,

                "failed_checks":
                analysis.failed_checks,

                "risk_level":
                analysis.risk_level
            }
        )

        reason = result.content

        recommendation = (
            "Follow the eligibility analysis and resolve failed checks."
        )

    except Exception:

        reason = (
            "Mission readiness determined using eligibility rules."
        )

        recommendation = (
            "Resolve failed checks before mission assignment."
        )

    return AstronautResponse(

        astronaut_id=request.astronaut_id,

        astronaut_name=request.astronaut_name,

        mission_type=request.mission_type,

        readiness_status=readiness_status,

        analysis=analysis,

        reason=reason,

        recommendation=recommendation
    )