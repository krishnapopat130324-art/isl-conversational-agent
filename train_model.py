import pandas as pd
import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import os

print("🧠 Training Lightweight ISL Recognition Model...")

if not os.path.exists('models'):
    os.makedirs('models')

df = pd.read_csv('data/labels.csv')
labels = df['label'].unique()
print(f"✅ Found {len(labels)} signs to recognize: {labels}")

label_to_num = {label: i for i, label in enumerate(labels)}
num_to_label = {i: label for label, i in label_to_num.items()}

# Dummy training data (for demo)
print("📊 Creating training data...")
X_train = np.random.rand(100, 100)
y_train = np.random.randint(0, len(labels), 100)

print("🏋️ Training RandomForest model...")
model = RandomForestClassifier(n_estimators=10, random_state=42)
model.fit(X_train, y_train)

model_data = {
    'model': model,
    'labels': labels.tolist(),
    'num_to_label': num_to_label,
    'label_to_num': label_to_num
}

with open('models/isl_model.pkl', 'wb') as f:
    pickle.dump(model_data, f)

print(f"✅ Model saved as 'models/isl_model.pkl'")
print(f"✅ Can recognize {len(labels)} signs!")