from crewai import Task
from agents.quiz_creator_agent import quiz_creator

def create_quiz_task(
    topic,
    study_task
):

    quiz_task = Task(

        description=(
            f"Create five easy practice questions "
            f"for the topic {topic}. "
            "Use the study plan provided. "
            "Do not provide answers."
        ),

        expected_output=(
            "Five beginner level questions "
            "without answers."
        ),

        agent=quiz_creator,

        context=[study_task]

    )

    return quiz_task