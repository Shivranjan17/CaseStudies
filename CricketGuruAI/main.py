from fastapi import FastAPI

from routers.cricket_router import router

app = FastAPI(
    title="CricketGuru AI"
)

app.include_router(router)