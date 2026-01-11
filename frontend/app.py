import streamlit as st
import requests

st.set_page_config(page_title="Fake News Detector")

st.title("📰 Fake News Detection App")
st.write("Enter news text to check whether it is Fake or Real")

API_URL = "http://127.0.0.1:8000/predict"

news = st.text_area("📝 News Text", height=200)

if st.button("Check News"):
    if news.strip() == "":
        st.warning("Please enter news text")
    else:
        response = requests.post(API_URL, json={"text": news})
        result = response.json()

        if result["prediction"] == "Real News":
            st.success(f"✅ Real News ({result['confidence']}%)")
        else:
            st.error(f"❌ Fake News ({result['confidence']}%)")
