import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="ALOMGIR BOMBER",
    page_icon="🔥",
    layout="centered"
)

# Custom CSS for styling (Glowing design & dark theme)
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0b0f19;
        color: #ffffff;
    }
    .main-title {
        font-size: 32px;
        font-weight: bold;
        color: #00ffcc;
        text-align: center;
        text-shadow: 0px 0px 10px rgba(0, 255, 204, 0.5);
    }
    .sub-title {
        font-size: 14px;
        color: #ff007f;
        text-align: center;
        margin-bottom: 20px;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f293d;
        color: #ffffff;
        border: 1px solid #00ffcc;
        border-radius: 8px;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #00ffcc;
        color: #0b0f19;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# App Header
div_html = """
<div class="main-title">ALOMGIR BOMBER</div>
<div class="sub-title">Developed by ALOMGIR | Elite Edition</div>
"""
st.markdown(div_html, unsafe_allow_html=True)

# Input Section
with st.container():
  st.markdown("---")
  target_number = st.text_input("📱 Target Phone Number:", placeholder="017xxxxxxxx")
  amount = st.slider("🔥 Amount (Count):", min_value=1, max_value=50, value=5)

  if st.button("🚀 START PROCESS"):
    if target_number:
      with st.spinner("Processing requests..."):
        # Progress simulation
        progress_bar = st.progress(0)
        for i in range(100):
          progress_bar.progress(i + 1)

        st.success(f"Process Completed Successfully! Total Sent: {amount}")
    else:
      st.error("Please enter a valid target phone number!")
