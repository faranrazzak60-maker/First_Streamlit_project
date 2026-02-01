import streamlit as st
import pandas as pd


st.title("assignment")

name=st.text_input("enter your input")

if name:
    st.write(f'Assalamualaikum, {name} welcome to my assignment:')


age=st.slider("select your age:",1,100,18)

st.write(f"{name} your age is {age}")

option=["Pakistan","Bangladesh","Uae"]
choice=st.selectbox("choose which country do you live in", option)

st.write(f"oh you live in {choice}")