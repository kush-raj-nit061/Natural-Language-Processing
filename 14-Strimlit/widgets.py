import streamlit as st
import pandas as pd

st.title("Srtreamlit Text Input")

name = st.text_input("Enter your name:")

age = st.slider("Select your age:", 0, 100, 25)

st.write(f"Your name is {name} and you are {age} years old.")

options = ["python", "java", "c++", "c#"]
choice = st.selectbox("Select a programming language:", options)
if name:
    st.write(f"Hello {name}") 

data = {
    "name": ["John", "Jane", "Bob", "Alice"],
    "age": [25, 30, 35, 40],
    "city": ["New York", "London", "Paris", "Tokyo"]

}

df = pd.DataFrame(data)
df.to_csv("sample.csv", index=False)
st.write(df)

uploaded_file = st.file_uploader("Choose a csv file",type="csv")
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)