import streamlit as st

# 1. কাস্টম CSS লোড করা
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# 2. এখন আপনার আগের HTML-এর উপাদানগুলোর মতো স্টাইল ব্যবহার করুন
st.title("আপনার অ্যাপের টাইটেল")

# উদাহরণ: আগের HTML-এর মতো একটি বক্স তৈরি করা
st.markdown("""
<div class="custom-box">
    <p>এখানে আপনার আগের HTML-এর মতো কিছু কন্টেন্ট থাকবে।</p>
</div>
""", unsafe_allow_html=True)import streamlit as st

# 1. কাস্টম CSS লোড করা
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# 2. এখন আপনার আগের HTML-এর উপাদানগুলোর মতো স্টাইল ব্যবহার করুন
st.title("আপনার অ্যাপের টাইটেল")

# উদাহরণ: আগের HTML-এর মতো একটি বক্স তৈরি করা
st.markdown("""
<div class="custom-box">
    <p>এখানে আপনার আগের HTML-এর মতো কিছু কন্টেন্ট থাকবে।</p>
</div>
""", unsafe_allow_html=True)                
                time.sleep(0.05)
        
        info_box.empty()
        st.success(f"✅ Process Completed Successfully! Total Sent: {success_count}")




