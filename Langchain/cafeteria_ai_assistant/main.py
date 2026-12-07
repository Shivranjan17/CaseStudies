from fastapi import FastAPI,HTTPException
from models.cafeteria_model import CafeteriaRequest,CafeteriaResponse
from services.llm_service import generate_recommendation

app=FastAPI(title='AI Cafeteria Menu Guidance Assistant')

@app.get('/')
def root():
    return {'application':'AI Cafeteria Menu Guidance Assistant','message':'Welcome'}

@app.get('/health')
def health():
    return {'status':'healthy'}

@app.post('/cafeteria/recommend',response_model=CafeteriaResponse)
def recommend(request:CafeteriaRequest):
    try:
        return generate_recommendation(request)
    except Exception:
        raise HTTPException(status_code=500,detail='Unable to process request')
