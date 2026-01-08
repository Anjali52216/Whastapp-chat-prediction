import streamlit as st
import pickle

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# App UI
st.set_page_config(page_title="WhatsApp Sender Predictor")

st.title("📱 WhatsApp Message Sender Predictor")

st.write("Enter a message to predict who sent it")

# User input
message = st.text_area("Message")

if st.button("Predict"):
    if message.strip() == "":
        st.warning("Please enter a message")
    else:
        prediction = model.predict([message])[0]

        sender_map = {
            0: "Anjali",
            1: "Malu"
        }

        st.success(f"Predicted Sender: **{sender_map[prediction]}**")
#deployment 
