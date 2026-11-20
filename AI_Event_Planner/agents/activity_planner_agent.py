from crewai import Agent
from config.settings import llm

activity_planner = Agent(
    role="Activity Planner",

    goal=(
        "Create event activities"
    ),

    backstory=(
        "You create fun and useful"
        " event activities for students."
    ),

    llm=llm,
    verbose=True,
    allow_delegation=False
)