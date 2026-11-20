from crewai import Agent
from config.settings import llm

study_planner = Agent(
    role="Study Planner",

    goal=(
        "Create beginner friendly study plans"
        " for learning Python topics"
    ),

    backstory=(
        "You are a learning coach."
        " You create practical study schedules"
        " for freshers."
    ),

    llm=llm,
    verbose=True,
    allow_delegation=False
)