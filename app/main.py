from fastapi import FastAPI
from app.database import engine, Base

app = FastAPI(
    title="Velum",
    description="Portal de iniciação da Ordem.",
    version="0.1.0"
)

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"mensagem": "A Ordem observa. A Ordem aguarda."}