from fastapi import FastAPI
import pandas as pd
import joblib

from pydantic import BaseModel
from typing import Optional

from ml.data_fetching import save_recommendation, engine
from ml.feature_engineering import engineer_features
from utils.rule_engine import adjust_category
from utils.final_output import build_final_output

from auth.auth_routes import router as auth_router
from fastapi.middleware.cors import CORSMiddleware


# ------------------ SCHEMAS ------------------

class PredictRequest(BaseModel):
    mood: str
    sleep_hours: float
    energy_level: int
    hunger: int
    time_slot: str
    next_task: str


class FeedbackRequest(BaseModel):
    category: str
    selected_keyword: str
    satisfaction: Optional[int] = None


# ------------------ APP ------------------

app = FastAPI(title="BrainBite AI")
app.include_router(auth_router)


@app.get("/")
def root():
    return {"status": "API running"}


# ------------------ LOAD MODEL ------------------

model = joblib.load("ml_model.pkl")


# ------------------ PREDICT ------------------

@app.post("/predict")
def predict(req: PredictRequest):

    data = req.dict()

    # 🔥 TEMP FIX (testing)
    # must exist in users table
    user_id = 1  

    # save user input
    pd.DataFrame([{
        "user_id": user_id,
        **data
    }]).to_sql("user_inputs", engine, if_exists="append", index=False)

    # ML prediction
    df = pd.DataFrame([data])
    df = engineer_features(df)

    raw_category = model.predict(df)[0]
    print("RAW CATEGORY:", raw_category)

    final_category = adjust_category(data, raw_category)
    print("FINAL CATEGORY AFTER RULE:", final_category)

    # save recommendation
    save_recommendation(pd.DataFrame([{
        "user_id": user_id,
        "category": final_category
    }]))

    result = build_final_output(data, final_category)
    return result


# ------------------ FEEDBACK ------------------

@app.post("/feedback")
def feedback(req: FeedbackRequest):

    user_id = 1  # same logged-in user (testing)

    pd.DataFrame([{
        "user_id": user_id,
        **req.dict()
    }]).to_sql(
        "user_feedback",
        engine,
        if_exists="append",
        index=False
    )

    return {
        "status": "success",
        "message": "Feedback saved"
    }


# ------------------ CORS ------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
