from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from models.training_model import TrainingRequest, TrainingResponse
from config.settings import *
from prompts.training_prompt import SYSTEMPROMPT,HUMANPROMPT
llm=AzureChatOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_deployment=AZURE_OPENAI_DEPLOYMENT,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_version=AZURE_OPENAI_API_VERSION)



structured_llm=llm.with_structured_output(TrainingResponse)

prompt=ChatPromptTemplate.from_messages(
    [
        ("system",SYSTEMPROMPT),
        ("human",HUMANPROMPT)
    ]
    )
chain=prompt|structured_llm

def generate_training_response(request:TrainingRequest)->TrainingResponse:
    response=chain.invoke({"employee_id":request.employee_id,"employee_name":request.employee_name,"topic":request.topic,"question":request.question})
    response.employee_id=request.employee_id
    response.employee_name=request.employee_name
    response.topic=request.topic
    response.status='success'
    return response
