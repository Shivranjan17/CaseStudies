from fastapi import FastAPI,HTTPException
from models.training_model import TrainingRequest,TrainingResponse
from services.llm_service import generate_training_response
app=FastAPI(title="Technical Training AI Assistant")
@app.get("/")
def root():
    return {"application":"Technical Training AI Assistant","message":"Welcome"}
@app.get("/health")
def health():
    return {"status":"healthy"}
@app.post('/training/ask',response_model=TrainingResponse)
def ask_training_question(request:TrainingRequest):
    try:
        return generate_training_response(request)
    except Exception:
        raise HTTPException(status_code=500,detail='Unable to process request')
