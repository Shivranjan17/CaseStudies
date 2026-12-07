from crewai import Task
from agents.Escalation_agent import escalation
from agents.Incident_agent import incident_analysis
from agents.Resolution_agent import resolution

def incident_anlysis_manager(incident_id,system_name,issue_description,affected_user,service_unavailable):
    incident_task = Task(
        description=f" You will get '{incident_id}','{system_name}', '{issue_description}',  and '{service_unavailable}' "
        " Validate inputs before starting the crew.You need to identify that issue write a summary about that incident category also" 
        "An incident must be classified as CRITICAL when the service is unavailable AND at least 100 users are affected. " ,
        expected_output="Incident summary, category and severity (LOW, MEDIUM, HIGH or CRITICAL).",
        agent=incident_analysis
        


    )
    return incident_task