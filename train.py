# Importing necessary libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib

# Load the dataset
file_path = 'dataset/winequality.csv'  # Update with the correct file path if needed
df = pd.read_csv(file_path)

# Preprocessing: Separate features and target
X = df.drop('quality', axis=1)
y = df['quality']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Random Forest Classifier
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
print("Classification Report:")
print(classification_report(y_test, y_pred))

# Save the model to disk
model_path = 'saved_model/wine_quality_model.pkl'  # Specify the desired path to save the model
joblib.dump(model, model_path)
print(f"Model saved to {model_path}")