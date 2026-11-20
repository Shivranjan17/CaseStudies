from crewai import Crew, Process

from agents.idea_generator_agent import idea_generator
from agents.activity_planner_agent import activity_planner
from agents.invitation_writer_agent import invitation_writer
from agents.quality_checker_agent import quality_checker

from tasks.idea_task import create_idea_task
from tasks.activity_task import create_activity_task
from tasks.invitation_task import create_invitation_task
from tasks.quality_task import create_quality_task


def main():

    print("==========================")
    print("AI EVENT PLANNER")
    print("Powered By CrewAI")
    print("==========================")

    event_name = input(
        "Enter Event Name: "
    ).strip()

    date = input(
        "Enter Event Date: "
    ).strip()

    audience = input(
        "Enter Target Audience: "
    ).strip()

    if (
        not event_name
        or not date
        or not audience
    ):
        print(
            "Please provide all inputs."
        )
        return

    idea_task = create_idea_task(
        event_name,
        audience
    )

    activity_task = create_activity_task(
        idea_task
    )

    invitation_task = create_invitation_task(
        event_name,
        date,
        audience,
        activity_task
    )

    quality_task = create_quality_task(
        event_name,
        date,
        invitation_task
    )

    event_crew = Crew(

        agents=[
            idea_generator,
            activity_planner,
            invitation_writer,
            quality_checker
        ],

        tasks=[
            idea_task,
            activity_task,
            invitation_task,
            quality_task
        ],

        process=Process.sequential,

        verbose=True
    )

    try:

        result = event_crew.kickoff()

        print("\n========== PART A : EVENT THEME ==========\n")
        print(idea_task.output.raw)

        print("\n========== PART B : ACTIVITIES ==========\n")
        print(activity_task.output.raw)

        print("\n========== PART C : INVITATION ==========\n")
        print(invitation_task.output.raw)

        print("\n========== PART D : CHECKLIST ==========\n")
        print(quality_task.output.raw)

        print("\n========== FINAL OUTPUT ==========\n")
        print(result.raw)

    except Exception as error:

        print(
            "CrewAI execution failed:",
            type(error).__name__
        )


if __name__ == "__main__":
    main()