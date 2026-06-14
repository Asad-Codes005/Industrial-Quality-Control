import time
import random
import requests

BACKEND_URL = "http://127.0.0.1:8000/api/sensor-data"

def generate_sensor_reading():
    is_anomaly = random.random() < 0.10
    
    if is_anomaly:
        temperature = round(random.uniform(95.0, 120.0), 2)
        torque = round(random.uniform(20.0, 32.0), 2)
        dimensions = round(random.uniform(12.5, 15.0), 2)
    else:
        temperature = round(random.uniform(65.0, 85.0), 2)
        torque = round(random.uniform(40.0, 50.0), 2)
        dimensions = round(random.uniform(9.8, 10.2), 2)
        
    return {
        "temperature": temperature,
        "torque": torque,
        "dimensions": dimensions
    }

if __name__ == "__main__":
    print("🚀 Sensor Simulator chal raha hai... Live data FastAPI ko send ho raha hai.")
    while True:
        data = generate_sensor_reading()
        try:
            response = requests.post(BACKEND_URL, json=data)
            print(f"📦 Sent: {data} -> Backend Response: {response.json()}")
        except Exception as e:
            print("❌ Backend connect nahi ho saka. Make sure uvicorn is running!")
            
        time.sleep(2)