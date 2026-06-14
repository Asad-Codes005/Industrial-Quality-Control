import pickle
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def generate_training_data():
    np.random.seed(42)
    n_samples = 2000
    
    temperatures = np.random.uniform(60.0, 115.0, n_samples)
    torques = np.random.uniform(25.0, 55.0, n_samples)
    dimensions = np.random.uniform(9.5, 14.0, n_samples)
    
    qualities = []
    root_causes = []
    
    for t, tr, d in zip(temperatures, torques, dimensions):
        causes = []
        if t > 95.0:
            causes.append("High Temperature")
        if tr < 35.0:
            causes.append("Low Torque")
        if d > 12.0:
            causes.append("Dimension Out of Bounds")
            
        if len(causes) > 0:
            qualities.append(1)
            root_causes.append(", ".join(causes))
        else:
            qualities.append(0)
            root_causes.append("None")
            
    df = pd.DataFrame({
        "temperature": temperatures,
        "torque": torques,
        "dimensions": dimensions,
        "quality": qualities
    })
    return df

if __name__ == "__main__":
    print("⏳ Generating training data...")
    df = generate_training_data()
    
    X = df[["temperature", "torque", "dimensions"]]
    y = df["quality"]
    
    print("🤖 Training Random Forest Model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    
    with open("factory_model.pkl", "wb") as f:
        pickle.dump(model, f)
        
    print("✅ Model trained successfully and saved as 'factory_model.pkl'!")