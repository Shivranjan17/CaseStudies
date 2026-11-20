from crewai import Agent
from config.settings import llm

topic_explainer = Agent(
    role="Python Topic Explainer",

    goal=(
        "Explain Python topics"
        " in simple words for beginners"
    ),

    backstory=(
        "You are an experienced Python trainer."
        " You explain technical concepts using"
        " very simple language and examples."
    ),

    llm=llm,
    verbose=True,
    allow_delegation=False
)