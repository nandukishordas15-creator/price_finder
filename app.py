import streamlit as st
st.title("helo world")
st.subheader("brewed with streamlit")
st.text("welcome to your first interactive app")
st.write("choose your fav anime from big 3: ")

anime=st.selectbox("anime: ",["naruto","one piece","bleach"])

st.write("you selected ",anime)

st.success("done")