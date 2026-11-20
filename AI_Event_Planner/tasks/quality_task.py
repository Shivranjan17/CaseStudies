from crewai import Task
from agents.quality_checker_agent import quality_checker

def create_quality_task(
    event_name,
    date,
    invitation_task
):

    quality_task = Task(

        description=(
            f"Check whether the plan contains "
            f"theme, activities, date and invitation "
            f"for the event {event_name}. "
            f"Date: {date}. "
            "If venue is not available, "
            "mark it as To be confirmed. "
            "List available and missing details."
        ),

        expected_output=(
            "Checklist of available and missing details."
        ),

        agent=quality_checker,

        context=[invitation_task]
    )

    return quality_task