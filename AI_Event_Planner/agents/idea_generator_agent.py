from crewai import Agent
from config.settings import llm

idea_generator = Agent(
    role="Event Idea Generator",

    goal=(
        "Suggest a suitable theme"
        " for student events"
    ),

    backstory=(
        "You are a creative event planner."
        " You suggest simple and engaging"
        " event themes."
    ),

    llm=llm,
    verbose=True,
    allow_delegation=False
)