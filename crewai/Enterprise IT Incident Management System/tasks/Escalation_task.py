from crewai import Task
from agents.Escalation_agent import escalation
from agents.Incident_agent import incident_analysis
from agents.Resolution_agent import resolution

def escalation_manager(incident_id,system_name,issue_description,affected_user,service_unavailable,resolution_task):
    escalation_task = Task(
        description=f" You will get {incident_id}, {system_name}, {issue_description},  and {service_unavailable} "
        " Validate inputs before starting the crew.You need to identify that issue write a summary about that incident category also" 
        "An incident must be classified as CRITICAL when the service is unavailable AND at least 100 users are affected." \
        "generate an escalation report " ,
        expected_output="Escalation report containing incident ID, business impact, severity, recommended action and escalation recipient role. ",
        agent=escalation,
        context=[resolution]
        


    )
    return escalation_task