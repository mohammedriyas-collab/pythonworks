import streamlit as st

from membership_view import MemberShipCreateListView
membership_instance=MemberShipCreateListView()

tab1,tab2=st.tabs(["ADD","LIST"])

with tab1:
    st.header("add membership")
    name=st.text_input("Enter name")
    phone=st.text_input("enter phone no")
    plan=st.selectbox("select plan",["1 month","2 month","3 month","other"])
    fee=st.number_input("enter fees")
    joined_on=st.date_input("select date")
    if st.button("add"):
        membership_instance.post(name=name,phone=phone,plan=plan,fee=fee,joined_on=joined_on)
        st.success("record inserted successfully...")




with tab2:
    st.header("list members")
    records=membership_instance.get()
    print(records)
    if records :
        st.table(records)
    else:
        st.warning("no records found...")

