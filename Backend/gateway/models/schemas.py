from pydantic import BaseModel

class SignupSchema(BaseModel): 
    fullname: str
    email: str
    phone: str
    password: str

class SigninSchema(BaseModel):
    username: str
    password: str