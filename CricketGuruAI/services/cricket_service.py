from openai import AzureOpenAI

from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION
)

from prompts.cricket_prompt import (
    SYSTEM_PROMPT,
    HUMAN_PROMPT
)

from models.cricket_model import (
    CricketRequest,
    CricketResponse
)


llm = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT,
    api_version=AZURE_OPENAI_API_VERSION
)


def cricket_answer(
        request: CricketRequest
) -> CricketResponse:

    user_prompt = HUMAN_PROMPT.format(
        user_name=request.user_name,
        knowledge_level=request.knowledge_level,
        question=request.question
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
        ]
    )

    answer = response.choices[0].message.content

    return CricketResponse(
        user_name=request.user_name,
        role="Indian Cricket AI Expert",
        answer=answer
    )