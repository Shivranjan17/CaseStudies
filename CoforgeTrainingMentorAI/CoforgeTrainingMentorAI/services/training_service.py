from openai import AzureOpenAI
from config.settings import *
from prompts.training_prompt import SYSTEM_PROMPT, HUMAN_PROMPT

client = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_version=AZURE_OPENAI_API_VERSION
)

def get_training_response(employee_name, experience_level, question):
    user_prompt = HUMAN_PROMPT.format(
        employee_name=employee_name,
        experience_level=experience_level,
        question=question
    )
    response = client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {'role':'system','content':SYSTEM_PROMPT},
            {'role':'user','content':user_prompt}
        ]
    )
    return response.choices[0].message.content
