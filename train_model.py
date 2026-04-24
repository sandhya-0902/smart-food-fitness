"""
Train a Decision Tree Classifier for diet recommendation.
Run this script ONCE to generate the model files.

Usage: python train_model.py
"""

import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
import pickle

# Step 1: Load the training data
print("Loading diet_data.csv...")
df = pd.read_csv("diet_data.csv")
print(f"  Loaded {len(df)} training records")

# Step 2: Encode categorical features (text -> numbers)
# ML models need numbers, not text. LabelEncoder converts:
#   "young" -> 0, "adult" -> 1, "senior" -> 2  (example)
print("Encoding features...")
encoders = {}
for col in ["age_group", "goal", "activity_level", "diet_pref"]:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le
    print(f"  {col}: {list(le.classes_)}")

# Step 3: Separate features (X) and target (y)
X = df[["age_group", "goal", "activity_level", "diet_pref"]]
y = df["recommendation"]

# Step 4: Train the Decision Tree model
print("Training Decision Tree model...")
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# Step 5: Calculate training accuracy
accuracy = model.score(X, y)
print(f"  Training Accuracy: {accuracy * 100:.1f}%")

# Step 6: Save the trained model and encoders using pickle
pickle.dump(model, open("diet_model.pkl", "wb"))
pickle.dump(encoders, open("diet_encoders.pkl", "wb"))

print("\nModel saved successfully!")
print("  diet_model.pkl    - the trained model")
print("  diet_encoders.pkl - the label encoders")
print("\nYou can now run: python app.py")
