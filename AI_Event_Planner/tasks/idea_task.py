from crewai import Task
from agents.idea_generator_agent import idea_generator

def create_idea_task(
    event_name,
    audience
):

    idea_task = Task(

        description=(
            f"Suggest one event theme for "
            f"the event {event_name}. "
            f"The target audience is {audience}. "
            "Provide one clear theme."
        ),

        expected_output=(
            "One event theme."
        ),

        agent=idea_generator
    )

    return idea_task