from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_ENDPOINT
)

from prompts.office_prompt import (
    SYSTEMPROMPT,
    HUMANPROMPT
)

from model.office_models import (
    VisitorRequest,
    VisitorResponse
)


llm = AzureChatOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT,
    api_version=AZURE_OPENAI_API_VERSION,
    temperature=0
)


structured_llm = llm.with_structured_output(
    VisitorResponse
)


prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEMPROMPT),
        ("human", HUMANPROMPT)
    ]
)


chain = prompt | structured_llm


def analyze(
    request: VisitorRequest
) -> VisitorResponse:

    result = chain.invoke(
        {
            "VisitorId": request.visitor_id,
            "VisitorName": request.visitor_name,
            "VisitorPurpose": request.purpose,
            "EmployeeName": request.employee_name,
            "VisitingTime": request.visit_time
        }
    )

    return result