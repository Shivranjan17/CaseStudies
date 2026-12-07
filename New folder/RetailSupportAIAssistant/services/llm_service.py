from models.retail_model import (
    CustomerRequest,
    CustomerAnalysis,
    CustomerResponse
)

from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_ENDPOINT
)

from prompts.retail_prompt import HUMANPROMPT, SYSTEMPROMPT

from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


llm = AzureChatOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_version=AZURE_OPENAI_API_VERSION
)

structured_llm = llm.with_structured_output(CustomerResponse)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEMPROMPT),
        ("human", HUMANPROMPT)
    ]
)

chain = prompt | structured_llm


def customer_response(request: CustomerRequest) -> CustomerResponse:

    response = chain.invoke(
        {
            "customer_id": request.customer_id,
            "customer_name": request.customer_name,
            "product_name": request.product_name,
            "query": request.query
        }
    )

    return response