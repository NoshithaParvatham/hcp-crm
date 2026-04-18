from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from database import SessionLocal, engine, Base
import models, schemas
from agent import run_agent

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize app
app = FastAPI()

# ✅ CORS (VERY IMPORTANT for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency: DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🟢 Root (optional)
@app.get("/")
def root():
    return {"message": "CRM Backend Running"}


# 🟢 Create interaction
@app.post("/log-interaction")
def create_interaction(data: schemas.InteractionCreate, db: Session = Depends(get_db)):
    new_data = models.Interaction(**data.dict())
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    return new_data


# 🟢 Get all interactions
@app.get("/interactions")
def get_all(db: Session = Depends(get_db)):
    return db.query(models.Interaction).all()


# 🟢 Update interaction
@app.put("/edit-interaction/{id}")
def update_interaction(id: int, data: schemas.InteractionCreate, db: Session = Depends(get_db)):
    item = db.query(models.Interaction).filter(models.Interaction.id == id).first()

    if not item:
        return {"error": "Not found"}

    for key, value in data.dict().items():
        setattr(item, key, value)

    db.commit()
    return item


# 🔥 AI endpoint (MOST IMPORTANT)
@app.post("/ai-log")
def ai_log(data: dict):
    user_input = data.get("message")

    if not user_input:
        return {"error": "No input provided"}

    result = run_agent(user_input)
    return result