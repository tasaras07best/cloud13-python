import streamlit as st
st.title("Μετατροπέας θερμοκρασίας")
st.write("Python εφαρμογή στο Cloud")
c = st.number_input("Θερμοκρασία σε Celsius", value=20.0)
f = c * 9 / 5 + 32
st.metric("Fahrenheit", f"{f:.2f} °F")
if c < 0:
 st.info("Θερμοκρασία κάτω από το μηδέν")
