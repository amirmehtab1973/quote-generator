import streamlit as st
import random

# List of quotes
quotes = [
    "The best way to get started is to quit talking and begin doing. – Walt Disney",
    "Don’t let yesterday take up too much of today. – Will Rogers",
    "It’s not whether you get knocked down, it’s whether you get up. – Vince Lombardi",
    "If you are working on something exciting, it will keep you motivated. – Steve Jobs",
    "Success is not in what you have, but who you are. – Bo Bennett",
    "Your time is limited, so don’t waste it living someone else’s life. – Steve Jobs",
    "Dream big and dare to fail. – Norman Vaughan",
]

# Streamlit UI
st.title("🎯 Random Quote Generator")

st.write("Click the button below to get a random motivational quote:")

if st.button("✨ Generate Quote"):
    quote = random.choice(quotes)
    st.success(quote)
