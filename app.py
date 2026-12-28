import streamlit as st

st.title("BCA Machine Learning Project")

st.write("Welcome to my application!")

name = st.text_input("Enter your name")

if name:
    st.success(f"Hello {name}!")

st.write("Docker is working successfully!")