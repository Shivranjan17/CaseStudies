from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from models.leave_model import LeaveRequest, LeaveResponse
from config.settings import *
from prompts.leave_prompt import SYSTEMPROMPT, HUMANPROMPT

llm = AzureChatOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_version=AZURE_OPENAI_API_VERSION
)

structured_llm = llm.with_structured_output(LeaveResponse)

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEMPROMPT),
    ("human", HUMANPROMPT)
])

chain = prompt | structured_llm

def generate_guidance(request: LeaveRequest) -> LeaveResponse:
    response = chain.invoke({
        'employee_name': request.employee_name,
        'leave_type': request.leave_type,
        'days_requested': request.days_requested,
        'question': request.question
    })

    response.employee_id = request.employee_id
    response.employee_name = request.employee_name
    response.status = 'success'
    return response
