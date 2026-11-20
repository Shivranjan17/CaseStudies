from fastapi import FastAPI

from routers.analysis_router import (
    router
)

app = FastAPI(
    title="Training Progress AI"
)

app.include_router(router)