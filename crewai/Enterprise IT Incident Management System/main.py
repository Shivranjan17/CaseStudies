from crewai import Process,Crew
from tasks.Incident_task import incident_anlysis_manager
from agents.Escalation_agent import escalation
from agents.Resolution_agent import resolution
from agents.Incident_agent import incident_analysis
from tasks.Escalation_task import escalation_manager
from tasks.Resolution_task import resolution_manager
def main():
    incident_id=input("Id of the incident is:")
    system_name=input("System Name :")
    issue_description=input("Description :")
    affected_user=input("No of user affected :")
    service_unavailable=input("Service Unavailable Yes or No:")

    incident_task = incident_anlysis_manager(incident_id,system_name,issue_description,affected_user,service_unavailable)
    resolution_task=resolution_manager(incident_id,system_name,issue_description,affected_user,service_unavailable,incident_task)
    escalation_task= escalation_manager(incident_id,system_name,issue_description,affected_user,service_unavailable,resolution_task)

    Manager = Crew(
        agents=[incident_analysis,resolution,escalation],
        tasks=[incident_anlysis_manager,escalation_manager,resolution_manager],
        process=Process.sequential,
        verbose=True

    )

    result= Manager.kickoff()
    print(incident_task.output.raw)
    print(resolution_task.output.raw)
    print(escalation_task.output.raw)

if __name__== "__main__":
 main()