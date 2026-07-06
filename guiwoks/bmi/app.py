import streamlit as st

st.title("BMI CALCULATOR")

heightincm = st.number_input("enter_height_cm") 

weightinkg = st.number_input("enter_the_weight")

if st.button("bmi"):

    heightin_meter= heightincm/100
    bmi=(weightinkg)/heightin_meter**2

    st.success(f"BMI is {bmi}")



    