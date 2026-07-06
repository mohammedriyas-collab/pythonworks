import streamlit as st 

st.title("calculator")

number1 = st.number_input("enter number1")
number2 = st.number_input("enter number2")

if st.button("sub"):
    result = number1 -number2

    st.success(f"substraction result = {result}") 