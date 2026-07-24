import streamlit as st
import requests
import time

# Page Configuration
st.set_page_config(
    page_title="ALOMGIR SMS Bomber",
    page_icon="🔥",
    layout="centered"
)

# Custom CSS for Neon Light Effect & Styling
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background-color: #080c14;
        color: #ffffff;
    }
    
    /* Neon Header Title */
    .neon-title {
        text-align: center;
        font-size: 30px;
        font-weight: bold;
        color: #00ffcc;
        text-shadow: 0 0 10px #00ffcc, 0 0 20px #00ffcc;
        margin-bottom: 0px;
    }
    
    /* Neon Subtitle / Developer Credit */
    .neon-subtitle {
        text-align: center;
        font-size: 14px;
        color: #ff007f;
        text-shadow: 0 0 8px #ff007f;
        margin-bottom: 25px;
    }
    
    /* Card Container with Neon Border */
    .neon-card {
        background: #111827;
        padding: 25px;
        border-radius: 15px;
        border: 2px solid #00ffcc;
        box-shadow: 0 0 20px rgba(0, 255, 204, 0.4);
    }
    
    /* Custom Button Style */
    .stButton>button {
        width: 100%;
        background: linear-gradient(45deg, #00ffcc, #ff007f);
        color: white;
        font-size: 16px;
        font-weight: bold;
        border-radius: 8px;
        border: none;
        padding: 12px;
        cursor: pointer;
        box-shadow: 0 0 12px #ff007f;
        transition: 0.3s;
    }
    .stButton>button:hover {
        opacity: 0.85;
        box-shadow: 0 0 22px #00ffcc;
    }
    
    /* Labels styling */
    label {
        color: #00ffcc !important;
        font-weight: 600 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Top Logo / Icon
st.markdown("<h1 style='text-align: center; font-size: 40px; margin-bottom: 0;'>🔥</h1>", unsafe_allow_html=True)

# Neon Header & Developer Credit
header_html = """
<div class="neon-title">ALOMGIR BOMBER</div>
<div class="neon-subtitle">Developed by ALOMGIR | Elite Edition</div>
"""
st.markdown(header_html, unsafe_allow_html=True)

# Hidden Backend APIs List (Secured inside python backend)
hidden_apis = [
    "https://api.ipify.org?format=json&phone={phone}",
    "https://jsonplaceholder.typicode.com/posts?phone={phone}",
    "https://randomuser.me/api/?phone={phone}"
]

# Main Form Card Layout
st.markdown('<div class="neon-card">', unsafe_allow_html=True)

with st.form("bomber_form"):
    target_number = st.text_input("📱 Target Phone Number:", placeholder="e.g., 017XXXXXXXX")
    
    amount = st.number_input("🔥 Amount (Count):", min_value=1, max_value=100, value=5)
    
    submitted = st.form_submit_button("🚀 START PROCESS")

st.markdown('</div>', unsafe_allow_html=True)

# Execution Logic
if submitted:
    if not target_number.strip():
        st.error("⚠️ Please enter a target phone number!")
    else:
        info_box = st.info(f"🚀 Initializing process for **{target_number}**...")
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        success_count = 0
        total_requests = int(amount) * len(hidden_apis)
        current_step = 0
        
        for i in range(int(amount)):
            for api in hidden_apis:
                current_step += 1
                final_url = api.replace("{phone}", target_number)
                
                try:
                    response = requests.get(final_url, timeout=3)
                    success_count += 1
                except Exception:
                    pass
                
                progress_percentage = min(current_step / total_requests, 1.0)
                progress_bar.progress(progress_percentage)
                status_text.text(v:=f"Processed: {success_count} / {total_requests} requests...")
                
                time.sleep(0.05)
        
        info_box.empty()
        st.success(f"✅ Process Completed Successfully! Total Sent: {success_count}")




