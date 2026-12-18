
import streamlit as st

st.title('Loan Application')

name = st.text_input("Enter Name")
age = st.number_input("Enter Your Age", min_value=0)
balance = st.number_input("Enter Your Balance", min_value=0)

if st.button("Click Me"):
    if age >= 18 and balance >= 50000:
        st.write("Congratulations!")
        st.balloons()
    else:
        st.write("Sorry, Not Approved")
