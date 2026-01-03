import requests
import streamlit as st

BASE_URL = "http://127.0.0.1:8000"

def get_poem(topic: str):
    response = requests.post(
        f"{BASE_URL}/poem/invoke",
        json={"input": {"topic": topic}}
    )
    return response.json()["output"]

def get_essay(topic: str):
    response = requests.post(
        f"{BASE_URL}/essay/invoke",
        json={"input": {"topic": topic}}
    )
    return response.json()["output"]

st.title("LangChain Demo With LLAMA2 API")

poem_topic = st.text_input("Write a poem on")
essay_topic = st.text_input("Write an essay on")

if poem_topic:
    st.subheader("Poem")
    st.write(get_poem(poem_topic))

if essay_topic:
    st.subheader("Essay")
    st.write(get_essay(essay_topic))
