from fastapi import FastAPI, HTTPException
from models.leave_model import LeaveRequest, LeaveResponse
from services.llm_service import generate_guidance

app = FastAPI(title='AI HR Leave Guidance Assistant')

@app.get('/')
def root():
    return {
        'application':'AI HR Leave Guidance Assistant',
        'message':'Welcome'
    }

@app.get('/health')
def health():
    return {'status':'healthy'}

@app.post('/leave/guide', response_model=LeaveResponse)
def leave_guide(request: LeaveRequest):
    try:
        return generate_guidance(request)
    except Exception:
        raise HTTPException(status_code=500, detail='Unable to process request')
