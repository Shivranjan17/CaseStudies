from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from models.helpdesk_model import HelpdeskRequest,HelpdeskResponse
from config.settings import *
from prompts.helpdesk_prompt import SYSTEMPROMPT,HUMANPROMPT

llm=AzureChatOpenAI(api_key=AZURE_OPENAI_API_KEY,azure_deployment=AZURE_OPENAI_DEPLOYMENT,azure_endpoint=AZURE_OPENAI_ENDPOINT,api_version=AZURE_OPENAI_API_VERSION)
structured_llm=llm.with_structured_output(HelpdeskResponse)
prompt=ChatPromptTemplate.from_messages([("system",SYSTEMPROMPT),("human",HUMANPROMPT)])
chain=prompt|structured_llm

def analyze_issue(request:HelpdeskRequest)->HelpdeskResponse:
    response=chain.invoke({"employee_name":request.employee_name,"issue_type":request.issue_type,"issue_description":request.issue_description})
    response.employee_id=request.employee_id
    response.employee_name=request.employee_name
    response.status='success'
    return response
