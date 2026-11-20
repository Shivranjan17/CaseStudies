from pydantic import BaseModel


class ReturnAnalysis(BaseModel):

    issue_category:str

    urgency:str

    evidence_sufficiency:str

    missing_information:list[str]

    reasoning_summary:str