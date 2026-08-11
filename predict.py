import pickle
from src.preprocess import clean_text

# Load model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def predict_scam(text):
    cleaned = clean_text(text)
    vector = vectorizer.transform([cleaned])
    
    prediction = model.predict(vector)[0]
    probability = model.predict_proba(vector)[0][1]
    
    return prediction, probability

# Test with sample message
if __name__ == "__main__":
    message = input("Paste job/scholarship message:\n")
    
    pred, prob = predict_scam(message)
    
    print("\nScam Probability:", round(prob * 100, 2), "%")
    
    if pred == 1:
        print("⚠️ Result: Likely SCAM")
    else:
        print("✅ Result: Likely GENUINE")
