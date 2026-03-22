import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from backend.predict import predict_price

st.title("📚 Book Price Predictor")

book_name = st.text_input("Enter Book Name")
author = st.text_input("Enter Author Name")

pages = st.number_input("Enter number of pages", min_value=0, step=1)
popularity = st.number_input("Enter popularity (0-100)", min_value=0, max_value=100)

if st.button("Predict Price"):
    price = predict_price(pages, popularity)

    st.success(f"📖 Book: {book_name}")
    st.success(f"✍️ Author: {author}")
    st.success(f"🔥 Popularity: {popularity}")
    st.success(f"💰 Predicted Price: ₹{price:.2f}")