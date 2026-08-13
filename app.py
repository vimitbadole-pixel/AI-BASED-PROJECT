import streamlit as st
st.title("My First Streamlit App")
st.write("Hellow vimit")
st.text("Lets start")

name = st.text_input("Enter name: ")
if st.button("Greet"):
    st.success(f"Hellow,{name}!")