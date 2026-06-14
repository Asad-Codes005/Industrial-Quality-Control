import sqlite3
import pickle
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

with open("factory_model.pkl", "rb") as f:
    model = pickle.load(f)

def init_db():
    conn = sqlite3.connect("factory_data.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL,
            torque REAL,
            dimensions REAL,
            quality TEXT,
            root_cause TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

init_db()

class SensorData(BaseModel):
    temperature: float
    torque: float
    dimensions: float

@app.post("/api/sensor-data")
def receive_sensor_data(data: SensorData):
    input_features = np.array([[data.temperature, data.torque, data.dimensions]])
    prediction = model.predict(input_features)[0]
    
    if prediction == 1:
        quality = "Fail"
        causes = []
        if data.temperature > 95.0:
            causes.append("High Temperature")
        if data.torque < 35.0:
            causes.append("Low Torque")
        if data.dimensions > 12.0:
            causes.append("Dimension Out of Bounds")
        root_cause = ", ".join(causes) if causes else "Machine Anomaly"
    else:
        quality = "Pass"
        root_cause = "None"
        
    conn = sqlite3.connect("factory_data.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO sensor_logs (temperature, torque, dimensions, quality, root_cause)
        VALUES (?, ?, ?, ?, ?)
    """, (data.temperature, data.torque, data.dimensions, quality, root_cause))
    conn.commit()
    conn.close()
    
    return {"status": "success", "quality": quality, "root_cause": root_cause}

@app.get("/api/logs")
def get_logs():
    conn = sqlite3.connect("factory_data.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sensor_logs ORDER BY id DESC LIMIT 50")
    rows = cursor.fetchall()
    conn.close()
    
    logs = []
    for row in rows:
        logs.append({
            "id": row[0],
            "temperature": row[1],
            "torque": row[2],
            "dimensions": row[3],
            "quality": row[4],
            "root_cause": row[5],
            "timestamp": row[6]
        })
    return logs