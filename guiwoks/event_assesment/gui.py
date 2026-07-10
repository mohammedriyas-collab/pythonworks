import streamlit as st

from event_views import EventCreateListView

event_c_l_v_instance = EventCreateListView()

tab1,tab2=st.tabs(["ADD","LIST"])

with tab1:

    st.header("add event mangements")

    title=st.text_input("enter the title")
    venue=st.text_input("enter the venue")
    date=st.date_input("select date")
    budget=st.number_input("enter the budget")
    organizer=st.text_input("enter organizer's")
    if st.button("add"):
        event_c_l_v_instance.post(title=title,venue=venue,date=date,budget=budget,organizer=organizer)
        st.success("record inserted successfully...")

with tab2:

    st.header("list events")

    records = event_c_l_v_instance.get()
    print(records)

    if records :
        st.table(records)
    else:
        st.warning("no record  found....")
