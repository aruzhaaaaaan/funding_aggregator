from fastapi import FastAPI
from app.api import auth


app = FastAPI(title="Funding Aggregator API")


@app.get("/")
async def root():
    return {"status": "ok", "service": "Funding Aggregator"}


@app.get("/healthz")
async def healthz():
    return {"status": "healthy"}


app.include_router(auth.router)
from app.api import grants

app.include_router(grants.router)
