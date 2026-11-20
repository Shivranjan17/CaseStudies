from crewai import Agent
from config.settings import llm

quiz_creator = Agent(
    role="Quiz Creator",

    goal=(
        "Create beginner level quiz questions"
    ),

    backstory=(
        "You prepare simple practice questions"
        " to help students revise concepts."
    ),

    llm=llm,
    verbose=True,
    allow_delegation=False
)