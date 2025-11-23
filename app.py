import streamlit as st
import pandas as pd

st.title("Job search india")
st.header("Welcome to HomePage")
st.subheader("This is a website to showcase different jobs ")
st.logo("artifacts/images/Y logo.jpg")

st.write("\n")
st.write("\n")
st.write("\n")
st.write("\n")
st.write("\n")

#with st.container():
#    st.subheader("Banking")
#    st.image("artifacts\images\banking.jpg")
#    st.subheader("Information Technology")
#    st.image("artifacts\images\Information-Technology.jpg")
#    st.subheader("healthcare")
#    st.image("artifacts\images\heathcare.jpg")

col1, col2, col3 = st.columns([2, 2, 2],gap="medium",vertical_alignment='center',border=True)
col1.subheader("Banking")
col1.image("artifacts/images/banking.jpg")
col2.subheader("Information Technology")
col2.image("artifacts/images/Information-Technology.jpg")
col3.subheader("healthcare")
col3.image("artifacts/images/heathcare.jpg")  
st.selectbox("Pick one", ["None","Banking", "Information technology","Healthcare"],placeholder="None")

price = st.slider("Enter Your Salary Expectation", min_value=10000, max_value=100000,step=10000,value=20000)
st.write(f"Your Selected salary expectation is :- {price}")
st.text_input("Enter Your name")
st.text_input("Enter your Contact no")
st.text_input("Enter your Email Id")
st.text_input("Enter Your Qualification")
st.text_area("Enter your full address")
if st.button("Submit"):
    st.switch_page("pages/Form_feedback.py")
