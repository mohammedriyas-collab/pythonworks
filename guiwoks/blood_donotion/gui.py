import streamlit as st
from blood_donor_view import BloodDonor
BloodDonor_instance = BloodDonor()

tab1,tab2=st.tabs(["ADD","list"])
     
with tab1:
    st.header ("add the doner details")
    name = st.text_input("enter the name")
    bloodgroup=st.selectbox("select group",["A+","A-","B+","B-","AB-","AB+","O+","O-"])
    phone=st.number_input("enter the number")
    city=st.text_input("enter the place")
    last_donation=st.date_input("enter the date")

    if st.button("ADD"):

        BloodDonor_instance.post(name=name,bloodgroup=bloodgroup,phone=phone,city=city,last_donation=last_donation)
        st.success("record inserted successfully...")


with tab2:
    st.header("list views")
    records=BloodDonor_instance.get()
    if records:
        st.table(records)
    else:
        st.warning("record not found")

