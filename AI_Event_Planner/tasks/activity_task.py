from crewai import Task
from agents.activity_planner_agent import activity_planner

def create_activity_task(
    idea_task
):

    activity_task = Task(

        description=(
            "Create four suitable activities "
            "based on the event theme."
        ),

        expected_output=(
            "Four event activities."
        ),

        agent=activity_planner,

        context=[idea_task]
    )

    return activity_task