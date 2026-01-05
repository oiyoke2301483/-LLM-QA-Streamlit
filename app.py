import streamlit as st
import google.genai as genai
import os
import string


def preprocess_question(question):
    # Lowercasing
    question = question.lower()
    # Tokenization (simple split)
    tokens = question.split()
    # Punctuation removal
    tokens = [word.strip(string.punctuation) for word in tokens if word.strip(string.punctuation)]
    return " ".join(tokens)

def get_gemini_response(preprocessed_question):
    try:
        client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
        response =client.models.generate_content(model="gemini-3-flash-preview",  contents=preprocessed_question)
        return response.text
    except Exception as e:
        return f"Error: {e}"

st.title("LLM-powered Question Answering System")

question = st.text_input("Enter your question:", "")

if question:
    st.subheader("Processed Question:")
    preprocessed_question = preprocess_question(question)
    st.write(preprocessed_question)

    st.subheader("LLM API Response:")
    answer = get_gemini_response(preprocessed_question)
    st.write(answer)

