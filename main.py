from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import random

app = FastAPI(title="Machine Monitoring API")

# Allow frontend (HTML pages) to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

alerts = []

# ---------- HOME API ----------
@app.get("/")
def home():
    return {"message": "Machine Monitoring Backend Running"}


# ---------- PREDICTION API ----------
@app.post("/predict")
def predict(data: dict):

    air = float(data["air_temp"])
    process = float(data["process_temp"])
    rpm = float(data["rpm"])
    torque = float(data["torque"])
    wear = float(data["tool_wear"])

    time = datetime.now().strftime("%H:%M:%S")

    status = "Normal"

    if rpm > 1800:
        alerts.insert(0, f"⚠ {time} RPM exceeded safe limit")
        status = "Failure Risk"

    if torque > 50:
        alerts.insert(0, f"⚠ {time} Torque anomaly detected")
        status = "Failure Risk"

    if wear > 12:
        alerts.insert(0, f"⚠ {time} Tool wear critical")
        status = "Failure Risk"

    return {"prediction": status}


# ---------- SENSOR SIMULATION ----------
def generate_sensor_data():

    air = round(random.uniform(295, 305), 2)
    rpm = round(random.uniform(1400, 2000), 2)
    torque = round(random.uniform(30, 60), 2)
    wear = round(random.uniform(5, 15), 2)

    time = datetime.now().strftime("%H:%M:%S")

    if rpm > 1800:
        alerts.insert(0, f"⚠ {time} RPM exceeded safe limit")

    if torque > 50:
        alerts.insert(0, f"⚠ {time} Torque anomaly detected")

    if wear > 12:
        alerts.insert(0, f"⚠ {time} Tool wear critical")

    return {
        "time": time,
        "air_temp": air,
        "rpm": rpm,
        "torque": torque,
        "wear": wear
    }


# ---------- SENSOR DATA API ----------
@app.get("/sensor")
def sensor_data():
    return generate_sensor_data()


# ---------- ALERT HISTORY ----------
@app.get("/alerts")
def get_alerts():
    return alerts[:20]