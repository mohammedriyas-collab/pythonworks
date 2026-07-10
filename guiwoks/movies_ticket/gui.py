import streamlit as st
from movie import  MovieBookingManager
movie_instance=MovieBookingManager()

tab1,tab2=st.tabs(["Add","list"])

with tab1:
    st.header("add movies  detail")
    movie_name=st.text_input("enter the movie name")
    screen_no=st.number_input("enter the screennumber")
    show_time=st.time_input("enter the time")
    seat_type=st.selectbox("select type",["silver","platinum","gold"])
    ticket_price=st.number_input("enter the amount")
    booking_date=st.date_input("enter the date")

    if st.button("ADD"):
        movie_instance.post(movie_name=movie_name,screen_no=screen_no,show_time=show_time,seat_type=seat_type,ticket_price=ticket_price,booking_date=booking_date)
        st.success("record inserted succssfully...")

with tab2:
    st. header("list movies")
    record =movie_instance.get()
    print(record)

    if record:
        st.table(record)
    else:
        st.warning("no record found.....")