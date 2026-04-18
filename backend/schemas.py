from pydantic import BaseModel

class InteractionBase(BaseModel):
    doctor_name: str
    interaction_type: str
    date: str
    notes: str
    sentiment: str
    follow_up: str

class InteractionCreate(InteractionBase):
    pass

class InteractionResponse(InteractionBase):
    id: int

    class Config:
        from_attributes = True