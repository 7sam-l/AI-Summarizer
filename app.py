import os
import streamlit as st
from openai import OpenAI

# Read API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("API key not found. Please set the OPENAI_API_KEY environment variable.")
else:
    client = OpenAI(api_key=api_key)

st.title("AI Text Summarizer")

text = st.text_area("Enter text to summarize:")

if st.button("Summarize") and api_key:
    with st.spinner("Summarizing..."):
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # cheaper model
            messages=[{"role": "user", "content": f"Summarize this:\n\n{text}"}],
        )
        summary = response.choices[0].message.content
        st.subheader("Summary:")
        st.write(summary)
else:
        st.warning("Please enter some text first.")
