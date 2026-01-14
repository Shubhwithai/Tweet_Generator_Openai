from openai import OpenAI
import streamlit as st
import os

# Load OpenAI API Key
os.environ["OPENAI_API_KEY"] = st.secrets["OPENAI_API_KEY"]

client = OpenAI()

# Prompt template
tweet_template = "Give me {number} tweets on {topic}"

st.header("Tweet Generator - SATVIK")
st.subheader("Generate tweets using Generative AI")

topic = st.text_input("Topic")
number = st.number_input(
    "Number of tweets",
    min_value=1,
    max_value=10,
    value=1,
    step=1
)

if st.button("Generate"):
    prompt = tweet_template.format(number=number, topic=topic)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    st.write(response.choices[0].message.content)
