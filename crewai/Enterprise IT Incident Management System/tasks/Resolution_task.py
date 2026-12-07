from crewai import Task
from agents.Escalation_agent import escalation
from agents.Incident_agent import incident_analysis
from agents.Resolution_agent import resolution

def resolution_manager(incident_id,system_name,issue_description,affected_user,service_unavailable,incident_task):
    resolution_task = Task(
        description=f" You will get {incident_id}, {system_name}, {issue_description}, and {service_unavailable} "
        " Validate inputs before starting the crew.You need to identify that issue write a summary about that incident category also" 
        "An incident must be classified as CRITICAL when the service is unavailable AND at least 100 users are affected. " \
        "You need to try  to resolve the issue based on the information provided " ,
        expected_output="Possible root cause, recommended resolution steps and estimated recovery time (labelled as an estimate). ",
        agent=resolution,
        context=[incident_analysis]


    )
    return resolution_task