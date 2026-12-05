from pydantic import BaseModel, EmailStr

#Registration
class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str
    role:str

#Login
class UserLogin(BaseModel):
    username:str
    password:str    