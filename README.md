# 🧠 API Injection Detection System

This repository contains a two-part framework designed for intelligent API threat analysis and automated dataset generation.  
It integrates a **machine learning–based detection engine** with a **live traffic collector**, enabling both supervised training and real-time behavioral analytics.

---

## 📁 Project Overview

### 🔹 1. `apiInjection/` — Detection Engine (Random Forest Model)

This component implements a **Random Forest–based classifier** that detects **API Injection behaviors** from structured datasets.

**Core functions:**
- Loads and merges preprocessed API traffic datasets.
- Cleans and encodes categorical data.
- Trains a `RandomForestClassifier` model to classify API behaviors.
- Exports:
  - Trained model: `rf_model.pkl`
  - Encoders: `label_encoders.pkl`
- Flask-based frontend to upload new datasets and visualize:
  - Accuracy, confusion matrix, classification report
  - Feature importance charts
  - Improvement suggestions for data quality

**Technology stack:**
- Python 3.x  
- Flask  
- scikit-learn  
- pandas  
- Chart.js (for frontend visualizations)

#### 🧩 Key Files
| File | Description |
|------|-------------|
| `app.py` | Flask web server for uploading datasets and viewing results |
| `model/train_model.py` | ML model training and persistence logic |
| `templates/index.html` | Dataset upload page |
| `templates/results.html` | Analysis and visualization dashboard |
| `model/rf_model.pkl` | Trained Random Forest model |
| `model/label_encoders.pkl` | Categorical feature encoders |

#### 🚀 Usage
```bash
cd apiInjection
python model/train_model.py     # Train and export the model
python app.py                   # Start the Flask web interface
```

Then open your browser at [http://127.0.0.1:5000](http://127.0.0.1:5000).

Upload a dataset (`.csv` or `.xlsx`) and visualize classification results and feature importances.

---

### 🔹 2. `api_injection_collector/` — Live API Traffic Collector

This component acts as a **lightweight telemetry system** that generates your training dataset automatically by observing live API traffic.  
It can be embedded into any Python or Node.js web project using a simple agent snippet.

**Purpose:**  
To autonomously create datasets with the following schema:
```
_id, inter_api_access_duration(sec), api_access_uniqueness,
sequence_length(count), vsession_duration(min), ip_type,
num_sessions, num_users, num_unique_apis, source,
behavior, behavior_type, classification
```

**Technology stack:**
- Python 3.x  
- Flask  
- Requests  
- (Optional) Node.js + Express for JS agent

#### 🧩 Key Files
| File | Description |
|------|-------------|
| `collector_app/app.py` | Central Flask collector to receive and store events |
| `collector_app/aggregator.py` | Converts incoming events → dataset row |
| `collector_app/utils.py` | Helper utilities (e.g., IP type detection) |
| `agent/flask_agent.py` | Python decorator to track Flask API calls |
| `agent/express_agent.js` | Node.js middleware to track Express API calls |
| `collector_app/dataset.csv` | Automatically generated dataset file |

---

## ⚙️ System Architecture

```
User’s API (Flask / Express)
          │
          │  (Agent sends telemetry)
          ▼
     ┌────────────────────────┐
     │   Collector (Flask)    │
     │  /collect endpoint     │
     │  appends rows to CSV   │
     └────────────────────────┘
          │
          ▼
  dataset.csv → used for ML model retraining
```

---

## 🧩 Quickstart

### Step 1 — Start the Collector
```bash
cd api_injection_collector/collector_app
pip install -r ../requirements.txt
python app.py
```
Runs at: [http://127.0.0.1:9000](http://127.0.0.1:9000)

---

### Step 2 — Integrate Agent in Any API

#### 🐍 Flask Example

```python
from flask import Flask
from flask_agent import track_api

app = Flask(__name__)

@app.route('/ping')
@track_api
def ping():
    return "pong"

if __name__ == '__main__':
    app.run(port=5000)
```

Set environment variable:
```bash
set COLLECTOR_URL=http://127.0.0.1:9000
```

Then call the endpoint (`/ping`).  
A new row will appear in `collector_app/dataset.csv`.

#### 💡 Express Example

```js
const express = require('express');
const trackAPI = require('./agent/express_agent');
const app = express();

app.use(trackAPI('http://127.0.0.1:9000'));
app.get('/', (req, res) => res.send('Hello from Node'));
app.listen(4000, () => console.log('Running on port 4000'));
```

---

## 📊 Dataset Example Output

| _id | inter_api_access_duration(sec) | api_access_uniqueness | sequence_length(count) | ip_type | source | classification |
|------|------|------|------|------|------|------|
| 1a23b... | 0.12 | 832 | 1 | public | flask-app | Unknown |
| 92cfa... | 0.09 | 734 | 1 | private | node-app | Unknown |

Each API call generates one entry, forming a continuous learning dataset for your detector.

---

## 🔄 Integration Flow

1. **Collector** continuously builds the dataset.  
2. **Detector** retrains periodically using `train_model.py`.  
3. **Web dashboard** allows you to upload new datasets and visualize classification insights.  

---

## 🧠 Future Expansion

- Add session-based aggregation (`sequence_length`, `vsession_duration`)  
- Integrate live model inference into collector (`rf_model.pkl` API scoring)  
- Implement automatic retraining pipeline  
- Add anomaly alerts and threat visualization dashboard  

---

## 🔐 Security Considerations

- Use HTTPS for collector endpoint `/collect`  
- Sign requests with API keys or HMAC tokens  
- Sanitize PII data before storage (hash IPs if necessary)  
- Apply rate limiting for public collectors  

---

## 🧩 Requirements

```
Flask
requests
pandas
scikit-learn
joblib
chart.js (frontend)
```

Install via:
```bash
pip install -r requirements.txt
```

---

## 🧩 Directory Tree (Simplified)

```
.
├── apiInjection/
│   ├── app.py
│   ├── model/
│   │   ├── train_model.py
│   │   ├── rf_model.pkl
│   │   └── label_encoders.pkl
│   ├── templates/
│   │   ├── index.html
│   │   └── results.html
│   └── static/css/styles.css
│
└── api_injection_collector/
    ├── collector_app/
    │   ├── app.py
    │   ├── aggregator.py
    │   ├── utils.py
    │   └── dataset.csv
    ├── agent/
    │   ├── flask_agent.py
    │   └── express_agent.js
    ├── requirements.txt
    └── README.md
```

---

## 📜 License

This project is open for academic and research use.  
For production or commercial usage, ensure compliance with applicable data-handling and privacy laws.

---

## ✉️ Author

**Project Lead:** Das  
*Computer Science Researcher & Developer*  
Focused on intelligent systems, automation, and security-driven AI solutions.
