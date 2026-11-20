from crewai import Agent
from config.settings import llm

quality_checker = Agent(
    role="Quality Checker",

    goal=(
        "Verify event planning details"
    ),

    backstory=(
        "You review event plans and"
        " identify missing information."
    ),

    llm=llm,
    verbose=True,
    allow_delegation=False
)