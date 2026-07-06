import streamlit as st

menu = st.sidebar.radio(
    "SELECT OPTION",
    ["ADDITION","SUBSTRACTION","MULTIPLICATION"]

)

if menu == "ADDITION":

    st.title("ADDITION")

    number1= st.number_input("enter number1")

    number2= st.number_input("enter number2")

    if st.button("addition"):
        result = number1 +number2

        st.success(f"ADDITION result{result}")

elif menu == "SUBSTRACTION":

    st.title("SUBSTRACTION")

    number1= st.number_input("enter number1")

    number2= st.number_input("enter number2")

    if st.button("substraction"):
        result = number1 -number2

        st.success(f"SUSTRACTION result{result}")

elif menu == "MULTIPLICATION":

    st.title("MULTIPLICATION")

    number1= st.number_input("enter number1")

    number2= st.number_input("enter number2")

    if st.button("multiply"):
        result = number1 *number2

        st.success(f"MULTIPLICATION result{result}")