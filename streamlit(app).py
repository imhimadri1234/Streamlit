import streamlit as st
import time as t


# title - it is used to ass the title of app
st.title("welcome to himadri")
# Header
st.header("machine learning")
#sub header
st.subheader("linear regression")
#to give information
st.info("information details of a user")
#warning
st.warning("come on time or else you will be marked absent")
#write
st.write("employee name")
st.write(range(50))
#error message
st.error("wrong password")
#success message
st.success("you have got A grade")
#markdown
st.markdown("# himadri")
st.markdown("## himadri")
st.markdown("### himadri")
st.markdown(":moon:")
st.text("himadri das")
#to write a caption
st.caption("caption is here")
#to display a mathematical equation
st.latex(r'''a+b x^2+c''')

#widget

#checkbox
st.checkbox('login')
#button
st.button("click")
#radio
st.radio("pick your gender",["male","female","others"])
#select box
st.selectbox("pick your course",["ml","cloud","deep learning"])
#multiselect
st.multiselect("choose the dept",["context","sales","marketing"])
#select slider
st.select_slider("rating",["bad","good","excellent","outstanding"])
#slider
st.slider("enter your number",0,50)
#number input
st.number_input("pick a number",0,100)
#text input
st.text_input("enter your email address")
#date input
st.date_input("opening ceremony")
#time input
st.time_input("hey whats the timing")
#text area
st.text_area("welome to himadri.hello learner")
#file uploader
st.file_uploader("upload your file/folder")
#color
st.color_picker("color")
#progress
st.progress(90)
#spinner
with st.spinner("just wait"):
    t.sleep(2)
#ballons
st.balloons()
#sidebar
st.sidebar.title("welcome to himadri")
st.sidebar.text_input("mail address")
st.sidebar.text_input("password")
st.sidebar.button("submit")
st.sidebar.radio("professional expert",["student","working"])

# data visualization
import pandas as pd
import numpy as np
st.title("Bar chart")
Data=pd.DataFrame(np.random.randn(50,2),columns=["x","y"])
st.bar_chart(Data)
st.title("line chart")
st.line_chart(Data)
st.title("area chart")
st.area_chart(Data)
