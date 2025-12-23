import streamlit as st
import pickle
from src.preprocess import clean_text

# Load model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

st.set_page_config(page_title="Scam Detection AI", page_icon="🚨")

st.title("🚨 AI-Based Job & Scholarship Scam Detector")
st.write("Paste a job or scholarship message below to check if it is a scam.")

# Red flag keywords
RED_FLAGS = [
    "pay", "fee", "deposit", "urgent", "limited",
    "no interview", "guaranteed", "registration"
]

user_input = st.text_area("Message")

if st.button("Detect Scam"):
    if user_input.strip() == "":
        st.warning("Please paste a message.")
    else:
        cleaned = clean_text(user_input)
        vector = vectorizer.transform([cleaned])
        
        prediction = model.predict(vector)[0]
        probability = model.predict_proba(vector)[0][1]

        st.subheader("🔍 Analysis")
        st.write(f"**Scam Probability:** {round(probability * 100, 2)}%")

        found_flags = [flag for flag in RED_FLAGS if flag in user_input.lower()]

        if prediction == 1:
            st.error("⚠️ Likely SCAM")

            if found_flags:
                st.write("### 🚩 Red Flags Found:")
                for flag in found_flags:
                    st.write(f"- {flag}")

            st.info(
                "### 🛡️ Safety Tips:\n"
                "- Never pay fees for jobs or scholarships\n"
                "- Verify on official websites\n"
                "- Avoid urgent or guaranteed offers"
            )
        else:
            st.success("✅ Likely GENUINE")
            st.write("No major scam indicators detected.")

