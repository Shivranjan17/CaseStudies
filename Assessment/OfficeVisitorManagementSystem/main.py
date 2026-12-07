from fastapi import FastAPI
from model.office_models import VisitorResponse,VisitorRequest,VisitorAnalysis
from service.office_service import analyze
app=FastAPI()

@app.post("/Visitor",response_model=VisitorResponse)
def Visitoranalyze(request:VisitorRequest):
    result= analyze(request)
    return result