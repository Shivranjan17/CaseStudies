import json

from langchain_core.prompts import PromptTemplate
from langchain_openai import AzureChatOpenAI

from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_ENDPOINT
)


llm = AzureChatOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
    deployment_name=AZURE_OPENAI_DEPLOYMENT,
    temperature=0
)


prompt = PromptTemplate(
    input_variables=[
        "ticket_id",
        "employee_id",
        "employee_name",
        "department",
        "issue_description",
        "affected_system"
    ],
    template="""
You are a Senior IT Support Engineer.

Analyze the following support ticket.

Ticket ID: {ticket_id}
Employee ID: {employee_id}
Employee Name: {employee_name}
Department: {department}
Issue Description: {issue_description}
Affected System: {affected_system}

Return ONLY valid JSON.

{{
    "issue_category":"",
    "priority_level":"",
    "suspected_root_cause":"",
    "impact_level":"",
    "troubleshooting_steps":[],
    "estimated_resolution_time":""
}}
"""
)

chain = prompt | llm


def analyze_ticket(ticket):

    response = chain.invoke(
        {
            "ticket_id": ticket.ticket_id,
            "employee_id": ticket.employee_id,
            "employee_name": ticket.employee_name,
            "department": ticket.department,
            "issue_description": ticket.issue_description,
            "affected_system": ticket.affected_system
        }
    )

    try:
        return json.loads(response.content)

    except Exception:

        return {
            "issue_category": "Other",
            "priority_level": "Medium",
            "suspected_root_cause": response.content,
            "impact_level": "Individual",
            "troubleshooting_steps": [],
            "estimated_resolution_time": "Unknown"
        }