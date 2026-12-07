from fastapi import FastAPI,HTTPException
from models.helpdesk_model import HelpdeskRequest,HelpdeskResponse
from services.llm_service import analyze_issue

app=FastAPI(title="AI IT Helpdesk Assistant")

@app.get("/")
def root():
    return {"application":"AI IT Helpdesk Assistant","message":"Welcome"}

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.post("/helpdesk/analyze",response_model=HelpdeskResponse)
def analyze(request:HelpdeskRequest):
    try:
        return analyze_issue(request)
    except Exception:
        raise HTTPException(status_code=500,detail="Unable to process request")
