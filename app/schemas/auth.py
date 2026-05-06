from pydantic import BaseModel

class RegisterSchema(BaseModel):
    email: str
    password: str
    role: str  # doctor / patient

class LoginSchema(BaseModel):
    email: str
    password: str