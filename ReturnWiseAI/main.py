from fastapi import FastAPI

from routers.returns_router import router

app = FastAPI(
    title="ReturnWise AI"
)

app.include_router(router)