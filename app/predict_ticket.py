import joblib

model = joblib.load("../model/ticket_classifier_model.pkl")

new_ticket = [
    "My laptop is not turning on and shows a black screen"
]


predicted_category = model.predict(new_ticket)[0]

print("Predicted Ticket Category:", predicted_category)

def assign_priority(ticket_type):
    if ticket_type == "Technical issue":
        return "High"
    elif ticket_type in ["Billing inquiry", "Cancellation request", "Refund request"]:
        return "Medium"
    else:
        return "Low"

priority = assign_priority(predicted_category)

print("Assigned Priority:", priority)

