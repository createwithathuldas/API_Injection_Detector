# Machine Learning Web Application

This is a Flask-based web application that provides a user interface for uploading datasets and making predictions using a trained Random Forest model.

## Project Structure

```
├── app.py                             # Flask main backend
├── model/
│   ├── train_model.py                 # Contains your ML code
│   ├── rf_model.pkl                   # Serialized Random Forest model
│   ├── label_encoders.pkl             # Encoded mappings
├── static/
│   ├── css/
│   │   └── styles.css
│   ├── js/
│   │   └── script.js
│   ├── images/
├── templates/
│   ├── index.html                     # Upload interface
│   ├── results.html                   # Visualization dashboard
├── uploads/
│   └── (user datasets uploaded here)
├── requirements.txt
└── README.md
```

## Setup Instructions

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Train the model:
   ```bash
   python model/train_model.py
   ```

4. Run the application:
   ```bash
   python app.py
   ```

The application will be available at `http://localhost:5000`

## Features

- File upload interface with drag-and-drop support
- Real-time data processing and prediction
- Interactive visualization dashboard
- Support for CSV and Excel file formats

## Model Training

To train your own model:

1. Place your training data in the appropriate format
2. Modify `model/train_model.py` with your specific model parameters
3. Run the training script
