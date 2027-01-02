import streamlit as st
import pandas as pd

st.title("Streamlit Text input")

name = st.text_input("Enter your name")

if name:
    st.write(f"Hello {name}!")

age=st.slider("Select your age", 1, 100, 25)
st.write(f"Your age is {age}")

options = ["Python", "Java", "C++", "JavaScript"]
choice = st.selectbox("Select your favorite programming language", options)
st.write(f"Your favorite programming language is {choice}")


data = {
    "Name": ["Chandan", "Atharva", "Anuradha", "Ananya"],
    "Age": [51, 25, 51, 14],
    "City": ["Pune", "Paris", "Mumbai", "Mumbai"]
}

df = pd.DataFrame(data)
st.write(df)

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)