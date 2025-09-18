from fastapi import FastAPI
from api import risks, risks_batch

app = FastAPI()

# Single prompt scoring
app.include_router(risks.router, prefix="/api")

# Batch scoring
app.include_router(risks_batch.router, prefix="/api")
