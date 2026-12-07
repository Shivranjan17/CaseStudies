from fastapi import FastAPI
from models.training_model import TrainingRequest, TrainingResponse
from services.training_service import get_training_response

app = FastAPI(title="Coforge TrainingMentor AI")

@app.get("/")
def home():
    return {"message":"TrainingMentor AI Running"}

@app.get("/api/training/health")
def health():
    return {"status":"healthy"}

@app.get("/api/training/role")
def role():
    return {
        "role":"Senior Corporate IT Trainer",
        "topics":["Python","Pandas","NumPy","MySQL","SQLAlchemy","FastAPI","Data Engineering","ETL","Generative AI","LLM","Prompt Engineering"]
    }

@app.post('/api/training/ask', response_model=TrainingResponse)
def ask_question(request: TrainingRequest):
    answer=get_training_response(request.employee_name, request.experience_level, request.question)
    return TrainingResponse(employee_name=request.employee_name, role='Corporate IT Training Assistant', answer=answer)
