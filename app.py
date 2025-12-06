import streamlit as st

st.title("Hello Sweety 🎀")
st.write("Your first web app is running successfully!")
st.subheader("Navigation Menu")

page = st.sidebar.radio("Go to:", ["Home", "About"])

if page == "Home":
    st.header("Home Page")
    st.write("Welcome to your very first Streamlit App 🚀")

elif page == "About":
    st.header("About Page")
    st.write("This app was created by Sweety with Chintu's guidance 💛")
