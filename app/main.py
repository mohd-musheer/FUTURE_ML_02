from fastapi import FastAPI
from pydantic import BaseModel
import joblib
from fastapi.responses import HTMLResponse

model = joblib.load("model/ticket_classifier_model.pkl")

app = FastAPI(title="Support Ticket Classification API")

class TicketRequest(BaseModel):
    text: str

def assign_priority(ticket_type: str):
    if ticket_type == "Technical issue":
        return "High"
    elif ticket_type in ["Billing inquiry", "Cancellation request", "Refund request"]:
        return "Medium"
    else:
        return "Low"

@app.get("/",response_class=HTMLResponse)
def home():
    with open('UI/index.html','r') as f:
        return f.read()

@app.post("/predict")
def predict_ticket(ticket: TicketRequest):
    predicted_category = model.predict([ticket.text])[0]
    priority = assign_priority(predicted_category)

    return {
        "ticket_category": predicted_category,
        "priority": priority
    }
