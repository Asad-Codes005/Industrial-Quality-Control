import streamlit as st
import requests
import pandas as pd
import time

st.set_page_config(page_title="Industrial Quality Control", layout="wide")
st.title("🏭 AI-Powered Industrial Quality Control Dashboard")

BACKEND_URL = "http://127.0.0.1:8000/api/logs"

def get_ai_recommendation(root_cause):
    recommendations = {
        "High Temperature": "1. Check cooling pump pressure. 2. Verify coolant fluid levels. 3. Inspect thermal sensors for calibration errors.",
        "Low Torque": "1. Inspect spindle motor belt tension. 2. Check electrical voltage stability. 3. Lubricate mechanical gears.",
        "Dimension Out of Bounds": "1. Calibrate CNC axis servo motors. 2. Inspect cutting tool wear. 3. Secure raw material clamping mechanism."
    }
    
    actions = []
    for cause, action in recommendations.items():
        if cause in root_cause:
            actions.append(action)
            
    if actions:
        return " | ".join(actions)
    return "Execute general system diagnostics and check mechanical alignment."

placeholder = st.empty()

while True:
    try:
        response = requests.get(BACKEND_URL)
        if response.status_code == 200:
            data = response.json()
            if data:
                df = pd.DataFrame(data)
                latest = df.iloc[0]
                
                with placeholder.container():
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.metric("Temperature", f"{latest['temperature']} °C")
                    with col2:
                        st.metric("Torque/Force", f"{latest['torque']} Nm")
                    with col3:
                        st.metric("Dimensions", f"{latest['dimensions']} mm")
                    with col4:
                        if latest['quality'] == "Pass":
                            st.success(f"Status: {latest['quality']}")
                        else:
                            st.error(f"Status: {latest['quality']}")
                            st.warning(f"Root Cause: {latest['root_cause']}")
                    
                    if latest['quality'] == "Fail":
                        st.info(f"🤖 **AI Troubleshooting Advisor:** {get_ai_recommendation(latest['root_cause'])}")
                        
                    st.subheader("📋 Real-Time Sensor Logs & System Diagnostics")
                    st.dataframe(df[["id", "timestamp", "temperature", "torque", "dimensions", "quality", "root_cause"]], use_container_width=True)
    except Exception as e:
        st.error("Connecting to Backend Server...")
        
    time.sleep(2)