from crewai import Crew, Process

from agents.topic_explainer_agent import topic_explainer
from agents.study_planner_agent import study_planner
from agents.quiz_creator_agent import quiz_creator

from tasks.topic_task import create_topic_task
from tasks.study_plan_task import create_study_plan_task
from tasks.quiz_task import create_quiz_task


def main():

    print("==========================")
    print("AI STUDY PLANNER")
    print("Powered By CrewAI")
    print("==========================")

    topic = input(
        "Enter Python topic: "
    ).strip()

    if not topic:
        print(
            "Please enter a valid topic."
        )
        return

    topic_task = create_topic_task(
        topic
    )

    study_task = create_study_plan_task(
        topic,
        topic_task
    )

    quiz_task = create_quiz_task(
        topic,
        study_task
    )

    study_crew = Crew(

        agents=[
            topic_explainer,
            study_planner,
            quiz_creator
        ],

        tasks=[
            topic_task,
            study_task,
            quiz_task
        ],

        process=Process.sequential,

        verbose=True
    )

    try:

        result = study_crew.kickoff()

        print(
            "\n========== PART A : EXPLANATION ==========\n"
        )
        print(
            topic_task.output.raw
        )

        print(
            "\n========== PART B : STUDY PLAN ==========\n"
        )
        print(
            study_task.output.raw
        )

        print(
            "\n========== PART C : QUIZ ==========\n"
        )
        print(
            quiz_task.output.raw
        )

        print(
            "\n========== FINAL OUTPUT ==========\n"
        )
        print(
            result.raw
        )

    except Exception as error:

        print(
            "CrewAI execution failed:",
            type(error).__name__
        )


if __name__ == "__main__":
    main()