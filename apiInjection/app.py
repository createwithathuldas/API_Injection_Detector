from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
import numpy as np
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

app = Flask(__name__)

# Load model and encoders
rf_model = joblib.load('model/model/rf_model.pkl')
label_encoders = joblib.load('model/model/label_encoders.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['dataset']
    if not file:
        return jsonify({'error': 'No file uploaded'}), 400

    # Load dataset
    if file.filename.endswith('.csv'):
        df = pd.read_csv(file)
    elif file.filename.endswith('.xlsx'):
        df = pd.read_excel(file)
    else:
        return jsonify({'error': 'Unsupported file format'}), 400

    df.columns = [c.strip().replace(' ', '_') for c in df.columns]

    # Drop identifier-like columns
    drop_cols = [col for col in df.columns if '_id' in col.lower() or 'uuid' in col.lower() or 'Unnamed' in col]
    df = df.drop(columns=drop_cols, errors='ignore')

    # Handle categorical encoding
    for col in df.select_dtypes(include=['object']).columns:
        if col in label_encoders:
            le = label_encoders[col]
            df[col] = df[col].apply(lambda x: x if x in le.classes_ else 'Unknown')
            if 'Unknown' not in le.classes_:
                le.classes_ = np.append(le.classes_, 'Unknown')
            df[col] = le.transform(df[col])
        else:
            df[col] = pd.factorize(df[col])[0]

    df = df.replace([np.inf, -np.inf], np.nan).fillna(0)

    # === Align features with model training ===
    model_features = rf_model.feature_names_in_  # built-in attribute since sklearn 1.0+
    for col in model_features:
        if col not in df.columns:
            df[col] = 0  # fill missing columns
    df = df[model_features]  # reorder and drop extras

    # === Predict ===
    try:
        y_pred = rf_model.predict(df)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

    # === Results ===
    df['predicted_classification'] = y_pred
    results = {
        'predictions_summary': df['predicted_classification'].value_counts().to_dict(),
        'feature_importance': dict(zip(model_features, rf_model.feature_importances_))
    }

    return render_template('results.html', results=results)

if __name__ == '__main__':
    app.run(debug=True)
