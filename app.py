from fastapi import FastAPI, Request, Form, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
import pandas as pd
import pickle

# -------------------------
# Load trained model
# -------------------------
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# -------------------------
# App & Templates
# -------------------------
app = FastAPI(title="Student Marks Predictor")
from fastapi.staticfiles import StaticFiles
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# -------------------------
# Fake user database (SIMPLE)
# -------------------------
USERS = {
    "purba": "8181"
}

# -------------------------
# Input schema
# -------------------------
class StudentInput(BaseModel):
    study_hours: float = Field(..., ge=0)
    attendance: float = Field(..., ge=0, le=100)
    previous_score: float = Field(..., ge=0, le=100)

# -------------------------
# Login Page
# -------------------------
@app.get("/", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

# -------------------------
# Login Logic
# -------------------------
@app.post("/login")
def login(
    username: str = Form(...),
    password: str = Form(...)
):
    if username in USERS and USERS[username] == password:
        response = RedirectResponse("/dashboard", status_code=302)
        response.set_cookie(key="user", value=username)
        return response
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

# -------------------------
# Dashboard Page
# -------------------------
@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request):
    user = request.cookies.get("user")
    if not user:
        return RedirectResponse("/")
    return templates.TemplateResponse("dashboard.html", {"request": request})

# -------------------------
# Prediction API
# -------------------------
@app.post("/predict")
def predict_marks(
    data: StudentInput,
    request: Request
):
    user = request.cookies.get("user")
    if not user:
        raise HTTPException(status_code=401, detail="Login required")

    input_df = pd.DataFrame(
        [[data.study_hours, data.attendance, data.previous_score]],
        columns=["study_hours", "attendance", "previous_score"]
    )

    prediction = model.predict(input_df)[0]

    return {"predicted_marks": round(float(prediction), 2)}

# -------------------------
# Logout
# -------------------------
@app.get("/logout")
def logout():
    response = RedirectResponse("/")
    response.delete_cookie("user")
    return response
