from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from models.cafeteria_model import CafeteriaRequest,CafeteriaResponse
from config.settings import *
from prompts.cafeteria_prompt import SYSTEMPROMPT,HUMANPROMPT

llm=AzureChatOpenAI(api_key=AZURE_OPENAI_API_KEY,azure_deployment=AZURE_OPENAI_DEPLOYMENT,azure_endpoint=AZURE_OPENAI_ENDPOINT,api_version=AZURE_OPENAI_API_VERSION)
structured_llm=llm.with_structured_output(CafeteriaResponse)
prompt=ChatPromptTemplate.from_messages([('system',SYSTEMPROMPT),('human',HUMANPROMPT)])
chain=prompt | structured_llm

def generate_recommendation(request:CafeteriaRequest)->CafeteriaResponse:
    response=chain.invoke({
        'employee_name':request.employee_name,
        'food_preference':request.food_preference,
        'budget':request.budget,
        'question':request.question
    })
    response.employee_id=request.employee_id
    response.employee_name=request.employee_name
    response.status='success'
    return response
