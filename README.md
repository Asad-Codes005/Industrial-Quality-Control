# 🏭 AI-Powered Industrial Quality Control System

An end-to-end Industrial IoT (IIoT) data pipeline integrated with a Machine Learning model for predictive quality control and automated maintenance troubleshooting.

## 🚀 Features
* **Real-time Data Streaming:** Simulates continuous assembly line sensor metrics (Temperature, Torque, Dimensions).
* **ML-Driven Predictive Quality:** Replaces static threshold rules with a trained **Random Forest Classifier** to instantly evaluate assembly line items.
* **Relational Persistence:** Fast logging of structural operational data into a local SQLite database.
* **Live Interactive Operations Dashboard:** Built with Streamlit, displaying operational health metrics and live streaming logs updated every 2 seconds.
* **Automated AI Troubleshooting Advisor:** Provides immediate, actionable mechanical remedies whenever a fault state is detected.

## 🛠️ Technical Stack
* **Backend Gateway:** FastAPI, Pydantic, Uvicorn
* **Machine Learning:** Scikit-learn, NumPy, Pandas
* **Database Layer:** SQLite3
* **Frontend UI:** Streamlit
* **Model Serialization:** Pickle

## 📐 Architecture Layout
```mermaid
graph TD
    A[Sensor Simulator] -->|HTTP POST / JSON Stream| B[FastAPI API Gateway]
    B <-->|Loads Model & Runs Inference| C[Scikit-Learn ML Model]
    B -->|Logs Data & Predictions| D[(SQLite Database)]
    E[Streamlit Dashboard] -->|HTTP GET / Polls Every 2s| B
    E -->|Triggers Alert| F[AI Troubleshooting Advisor]