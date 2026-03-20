import streamlit as st
from agent import react_agent

st.title(" Math Reasoning Agent")

question = st.text_input("Enter your math question:")

if st.button("Solve"):
    if question:
        st.write("### Answer:")
        react_agent(question)