from crewai import Task
from agents.topic_explainer_agent import topic_explainer

def create_topic_task(topic):

    topic_task = Task(
        description=(
            f"Explain the Python topic: {topic}. "
            "Use simple English. "
            "Provide one small Python example. "
            "The learner is a complete beginner."
        ),

        expected_output=(
            "Simple explanation of the topic "
            "with one example."
        ),

        agent=topic_explainer
    )

    return topic_task