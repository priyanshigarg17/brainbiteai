from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
import pandas as pd
from ml.data_fetching import engine
from auth.security import hash_password, verify_password

router = APIRouter(prefix="/auth", tags=["Auth"])

class SignupRequest(BaseModel):
    name: str
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

@router.post("/signup")
def signup(data: SignupRequest):

    existing = pd.read_sql(
        "SELECT * FROM users WHERE email = %s",
        engine,
        params=(data.email,)   # 🔥 list, dict nahi
    )

    if not existing.empty:
        raise HTTPException(status_code=400, detail="Email already registered")

    df = pd.DataFrame([{
        "name": data.name,
        "email": data.email,
        "password_hash": hash_password(data.password)
    }])

    df.to_sql("users", engine, if_exists="append", index=False)

    return {"message": "Signup successful"}

@router.post("/login")
def login(data: LoginRequest):

    user = pd.read_sql(
        "SELECT * FROM users WHERE email = %s",
        engine,
         params=(data.email,)
    )


    if user.empty:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    user = user.iloc[0]

    if not verify_password(data.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
        "message": "Login successful",
        "user_id": int(user["id"]),
        "name": user["name"],
        "email": user["email"]
    }
