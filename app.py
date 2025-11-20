import os
import streamlit as st
import httpx
from openai import OpenAI

# Initialize OpenAI client with SSL skip patch
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

transport = httpx.HTTPTransport(verify=False)   # Skip SSL verification (local dev only)
client._client._transport = transport

st.title("IEP Goal Generator (RAG Pipeline)")

student_info = st.text_area("Student Info (age, grade, interests, etc.)")
assessment = st.text_area("Assessment Results / Vision")

def get_rag_response(student_info, assessment, openai_client):
    prompt = (
        f"Student Info:\n{student_info}\n\n"
        f"Assessment Results:\n{assessment}\n\n"
        "Generate detailed IEP goals and objectives:"
    )
    try:
        response = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=600,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating response: {e}"

if st.button("Generate IEP Goals"):
    output = get_rag_response(student_info, assessment, client)
    st.markdown("### Generated IEP Goals & Objectives")
    st.write(output)

