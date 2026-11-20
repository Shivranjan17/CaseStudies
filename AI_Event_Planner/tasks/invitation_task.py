from crewai import Task
from agents.invitation_writer_agent import invitation_writer

def create_invitation_task(
    event_name,
    date,
    audience,
    activity_task
):

    invitation_task = Task(

        description=(
            f"Write a short invitation for "
            f"{event_name}. "
            f"Date: {date}. "
            f"Audience: {audience}. "
            "Keep it friendly and simple."
        ),

        expected_output=(
            "A concise invitation message."
        ),

        agent=invitation_writer,

        context=[activity_task]
    )

    return invitation_task