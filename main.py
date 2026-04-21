from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

# Allow Godot to talk to this server without security blockages
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- MOCK AI FUNCTIONS ---
def run_deep_learning_model(symptoms: str):
    """
    Simulates your Deep Learning model predicting severity.
    Later, you will replace this with actual model.predict() logic.
    """
    severities = ["Low", "Medium", "Critical", "Critical"] 
    # Weighted slightly towards Critical for drama in the demo!
    return random.choice(severities)

def run_reinforcement_learning_route():
    # Shrink the range to the center streets only
# Example of wider range in your Python script:
    best_x = round(random.uniform(-12.2, 12.2), 2)
    best_z = round(random.uniform(-12.2, 12.2), 2)
    return best_x, best_z

# --- THE API ENDPOINT ---
@app.get("/api/emergencies/latest")
async def get_latest_emergency():
    # 1. Simulate receiving data from a patient app
    patient_symptoms = "Chest pain and shortness of breath"
    
    # 2. Run the AI Models
    predicted_severity = run_deep_learning_model(patient_symptoms)
    target_x, target_z = run_reinforcement_learning_route()
    
    # 3. Format the JSON payload exactly how Godot expects it
    payload = {
        "incident_id": f"SYS-{random.randint(1000, 9999)}",
        "severity": predicted_severity,
        "target_x": target_x,
        "target_z": target_z,
        "status": "Dispatching Ambulance"
    }
    
    print(f"Server generated emergency at X:{target_x}, Z:{target_z}")
    return payload