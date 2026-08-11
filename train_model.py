import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import pickle

from src.preprocess import clean_text

# Load data
scam = pd.read_csv("data/scam.csv")
genuine = pd.read_csv("data/genuine.csv")

# Combine data
data = pd.concat([scam, genuine], ignore_index=True)

# Clean text
data["cleaned_text"] = data["text"].apply(clean_text)

# Features and labels
X = data["cleaned_text"]
y = data["label"]

# Convert text to numbers
vectorizer = TfidfVectorizer(max_features=3000)
X_vec = vectorizer.fit_transform(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_vec, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression()
model.fit(X_train, y_train)

# Test model
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

# Save model and vectorizer
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model and vectorizer saved successfully!")
