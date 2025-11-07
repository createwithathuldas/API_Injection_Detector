import os
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import numpy as np

# === Create model directory if missing ===
os.makedirs("model", exist_ok=True)

# === Load datasets ===
main_df = pd.read_csv('../uploads/supervised_dataset_modified.csv')
behavior_df = pd.read_excel('../uploads/remaining_behavior_ext_modified.xlsx')

# === Clean column names ===
main_df.columns = [c.strip().replace(' ', '_') for c in main_df.columns]
behavior_df.columns = [c.strip().replace(' ', '_') for c in behavior_df.columns]

# === Merge datasets ===
merged_df = pd.merge(main_df, behavior_df[['behavior', 'behavior_type', '_id']], on='_id', how='left')

# Drop unwanted columns
for col in ['_id', 'Unnamed:_0']:
    if col in merged_df.columns:
        merged_df = merged_df.drop(columns=[col])

# === Replace inf/nan/invalid values ===
merged_df = merged_df.replace([np.inf, -np.inf], np.nan)

# Convert any non-numeric garbage to NaN
for col in merged_df.columns:
    if merged_df[col].dtype == 'object':
        merged_df[col] = merged_df[col].astype(str).replace('nan', np.nan)

# Fill numeric NaN with column means, categorical NaN with 'Unknown'
for col in merged_df.columns:
    if merged_df[col].dtype in [np.float64, np.int64]:
        merged_df[col] = merged_df[col].fillna(merged_df[col].mean())
    else:
        merged_df[col] = merged_df[col].fillna('Unknown')

# === Encode categorical features ===
label_encoders = {}
for col in merged_df.select_dtypes(include=['object']).columns:
    le = LabelEncoder()
    merged_df[col] = le.fit_transform(merged_df[col].astype(str))
    label_encoders[col] = le

# === Verify no missing values remain ===
if merged_df.isnull().sum().sum() > 0:
    print("⚠️ Warning: NaNs still present, auto-filling with 0.")
    merged_df = merged_df.fillna(0)

# === Separate features and target ===
if 'classification' not in merged_df.columns:
    raise ValueError("❌ 'classification' column not found in dataset. Check your CSV headers.")

X = merged_df.drop(columns=['classification'])
y = merged_df['classification']

# === Train-test split ===
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# === Train Random Forest ===
rf_model = RandomForestClassifier(n_estimators=200, max_depth=12, random_state=42)
rf_model.fit(X_train, y_train)

# === Evaluate ===
y_pred = rf_model.predict(X_test)

print(f"\n✅ Training Complete!")
print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# === Save model and encoders ===
joblib.dump(rf_model, 'model/rf_model.pkl')
joblib.dump(label_encoders, 'model/label_encoders.pkl')

print("\n💾 Model and encoders saved to /model/")
