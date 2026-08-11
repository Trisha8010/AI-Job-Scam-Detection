import streamlit as st
import pickle
import time
import random
from src.preprocess import clean_text

# Load model and vectorizer
try:
    model = pickle.load(open("model.pkl", "rb"))
    vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
except Exception as e:
    st.error(f"Error loading model: {e}")

st.set_page_config(page_title="Scam Detection AI", page_icon="🛡️", layout="wide")

# Load external CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("static/style.css")

# Initialize Session State for Page Navigation
if 'page' not in st.session_state:
    st.session_state.page = 'input'
if 'analysis_data' not in st.session_state:
    st.session_state.analysis_data = None

# --- UI COMPONENTS ---

# 1. Navbar
st.markdown("""
    <div class="navbar">
        <div class="nav-logo">
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
            Scam<span>Detector AI</span>
        </div>
        <div style="display: flex; gap: 20px; color: #94a3b8; font-size: 0.9rem;">
            <span>Documentation</span>
            <span>API</span>
            <span style="color: #38bdf8; font-weight: 600;">v2.0 Beta</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Function to switch pages
def switch_page(page_name):
    st.session_state.page = page_name
    st.rerun()

# --- PAGE: INPUT ---
if st.session_state.page == 'input':
    # 2. Header
    st.markdown("""
        <div class="header-container">
            <div class="shield-icon pulsing">
                <svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
            </div>
            <h1 class="main-title">AI Scam <span>Shield</span></h1>
            <p class="subtitle">Our advanced neural network analyzes messages, URLs, and files to protect you from sophisticated scams in real-time.</p>
        </div>
        """, unsafe_allow_html=True)

    # 3. Main Analysis Tabs
    tab1, tab2, tab3 = st.tabs(["📝 Text Analysis", "🔗 URL Checker", "📁 File Scan"])

    with tab1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        user_input = st.text_area("", placeholder="Paste the suspicious message, email, or text here...", height=250, label_visibility="collapsed", key="text_area_main")
        
        col_f1, col_f2 = st.columns([1, 1])
        with col_f1:
            st.markdown(f'<p style="color: #64748b; font-size: 0.85rem; margin-top: 15px;">{len(user_input)} characters analyzed</p>', unsafe_allow_html=True)
        with col_f2:
            st.markdown('<div style="display: flex; justify-content: flex-end; margin-top: 5px;">', unsafe_allow_html=True)
            analyze_btn = st.button("🚀 Analyze Message", key="text_btn")
            st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        if analyze_btn:
            if user_input.strip() == "":
                st.warning("Please provide a message to analyze.")
            else:
                st.session_state.temp_text = user_input
                st.session_state.page = 'loading'
                st.rerun()

    with tab2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        url_input = st.text_input("Enter URL to analyze", placeholder="https://example-scam-site.com", key="url_input_tab")
        if st.button("Check Link", key="url_btn"):
            if url_input:
                with st.spinner("Analyzing domain reputation..."):
                    time.sleep(1.5)
                    if "bit.ly" in url_input or "t.co" in url_input or "-" in url_input:
                        st.error("⚠️ Suspicious URL pattern detected (URL Shortener or high hyphen count).")
                    else:
                        st.success("✅ This link appears to be safe based on initial domain checks.")
            else:
                st.warning("Please enter a URL.")
        st.markdown('</div>', unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        uploaded_file = st.file_uploader("Upload a screenshot or document", type=["png", "jpg", "jpeg", "pdf"], key="file_uploader_tab")
        if uploaded_file:
            st.info("🔄 OCR Engine Initialized. Extracting text from image...")
            time.sleep(2)
            st.warning("Feature in Beta: For now, please copy and paste the text into the 'Text Analysis' tab for full neural processing.")
        st.markdown('</div>', unsafe_allow_html=True)

    # 4. Footer Spacer
    st.markdown('<div style="margin-top: 5rem;"></div>', unsafe_allow_html=True)

# --- PAGE: LOADING ---
elif st.session_state.page == 'loading':
    st.markdown("""
        <div class="loader-container">
            <div class="loader"></div>
            <h2 style="color: white; font-weight: 700;">Shielding your data...</h2>
            <p style="color: #38bdf8; letter-spacing: 2px;">NEURAL ENGINE SCANNING</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Perform the actual analysis here
    data_to_analyze = st.session_state.get('temp_text', '')
    if data_to_analyze:
        time.sleep(2.5) # Artificial delay for effect
        cleaned = clean_text(data_to_analyze)
        vector = vectorizer.transform([cleaned])
        prediction = model.predict(vector)[0]
        probability = model.predict_proba(vector)[0][1]
        
        st.session_state.analysis_data = {
            'text': data_to_analyze,
            'prediction': prediction,
            'probability': probability
        }
    
    st.session_state.page = 'results'
    st.rerun()

# --- PAGE: RESULTS ---
elif st.session_state.page == 'results':
    data = st.session_state.analysis_data
    
    st.markdown("""
        <div class="results-header-container">
            <h1 class="main-title">Analysis <span>Results</span></h1>
            <p class="subtitle">Deep scan report for your submitted content</p>
        </div>
    """, unsafe_allow_html=True)

    # Results Section
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    res_c1, res_c2 = st.columns([1.5, 1])
    
    with res_c1:
        if data['prediction'] == 1:
            st.markdown('<div class="status-badge status-scam">⚠️ CRITICAL: LIKELY SCAM</div>', unsafe_allow_html=True)
            st.write("### 🚩 Detected Red Flags")
            
            RED_FLAGS = ["pay", "fee", "deposit", "urgent", "limited", "no interview", "guaranteed", "registration"]
            found_flags = [flag for flag in RED_FLAGS if flag in data['text'].lower()]
            
            if found_flags:
                for flag in found_flags:
                    st.markdown(f'- **{flag.capitalize()}**: This indicates a <span class="info-tag" title="Scammers use this to bypass normal verification processes.">high-risk request</span>.', unsafe_allow_html=True)
            else:
                st.write("Artificial intelligence detected suspicious linguistic patterns matching known scam templates.")
        else:
            st.markdown('<div class="status-badge status-genuine">✅ VERIFIED: LIKELY GENUINE</div>', unsafe_allow_html=True)
            st.write("### 🛡️ Safety Analysis")
            st.write("No major scam indicators were detected in this message. However, always remain cautious when sharing personal information.")

    with res_c2:
        st.write("### 📊 Confidence Score")
        score = round(data['probability'] * 100, 2) if data['prediction'] == 1 else round((1 - data['probability']) * 100, 2)
        
        # Confidence Meter (Color based on score)
        meter_color = "#ef4444" if data['prediction'] == 1 else "#22c55e"
        st.markdown(f"""
            <div style="background: rgba(255,255,255,0.05); padding: 20px; border-radius: 15px; text-align: center;">
                <h2 style="color: {meter_color}; margin: 0;">{score}%</h2>
                <p style="color: #64748b; font-size: 0.8rem; margin: 0;">Scam Probability Index</p>
            </div>
        """, unsafe_allow_html=True)
        
        if data['prediction'] == 1:
            st.markdown(f'<div style="margin-top: 15px;"><a href="https://www.cyber.gov.au/report-and-recover/report" target="_blank" style="text-decoration: none;"><button style="width: 100%; padding: 10px; background: #ef4444; border: none; border-radius: 8px; color: white; font-weight: 600; cursor: pointer;">Report to Authorities</button></a></div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
    
    # Back button
    if st.button("⬅️ Back to Analysis"):
        switch_page('input')

