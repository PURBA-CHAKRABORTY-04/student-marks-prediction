Student Marks Prediction System

A full-stack Machine Learning web application that predicts student marks based on study habits, built using FastAPI, scikit-learn, and a custom-designed HTML/CSS frontend with authentication.
**Tech Stack**
Backend

Python 3.10+

FastAPI

Pydantic

Pandas

scikit-learn

Uvicorn

Frontend

HTML5

CSS3 (Custom animated UI)

Jinja2 Templates
**Machine Learning Model**
used random forst model and achieved an accuracy of 92% in the model

The model predicts final marks based on:

study_hours – Hours studied per day

attendance – Attendance percentage

previous_score – Previous exam score

Model is serialized and loaded using pickle.
**Results**
Accuracy : 0.9292035398230089
Precision: 0.9775280898876404
Recall   : 0.9354838709677419
F1 Score : 0.9560439560439561
**$$
**🔄 Application Flow**
$$
**
User opens Login Page

Enters credentials

Server validates user

Cookie is set on success

Redirect to Dashboard

User enters student data

ML model predicts marks

Result displayed on screen
