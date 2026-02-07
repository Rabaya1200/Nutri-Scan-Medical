import streamlit as st
import requests

st.title("💊 NutriScan Medical AI")
st.write("Upload a pill bottle or food label to check for medical risks.")

file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

if file:
    st.image(file, caption="Label Preview", use_container_width=True)
    if st.button("Check Safety"):
        # Send image to FastAPI backend
        response = requests.post("http://127.0.0.1:8000/analyze", files={"file": file})
        if response.status_code == 200:
            data = response.json()
            st.info(f"Detected Text: {data['text']}")
            if data['risks']:
                for r in data['risks']: st.error(r)
            else:
                st.success("No common interactions found! Consult a doctor for confirmation.")