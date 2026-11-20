from crewai import Agent
from config.settings import llm

invitation_writer = Agent(
    role="Invitation Writer",

    goal=(
        "Write short and friendly invitations"
    ),

    backstory=(
        "You write professional and"
        " attractive event invitations."
    ),

    llm=llm,
    verbose=True,
    allow_delegation=False
)