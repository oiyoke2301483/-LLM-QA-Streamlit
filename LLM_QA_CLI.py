import google.genai as genai
import os
import string

# Configure your API key
# Replace "YOUR_API_KEY" with your actual Gemini API key
# It is recommended to set your API key as an environment variable (e.g., GEMINI_API_KEY).
# Alternatively, you can pass it directly when initializing the model:
# model = genai.GenerativeModel('gemini-pro', api_key="YOUR_API_KEY")
# For more information, refer to the official Google GenAI documentation.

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
        response =client.models.generate_content(model="gemini-3.0-flash", contents=preprocessed_question)
        return response.text
    except Exception as e:
        return f"Error: {e}"

def main():
    print("Welcome to the LLM-powered Q&A CLI!")
    while True:
        question = input("\nEnter your question (or 'quit' to exit): ")
        if question.lower() == 'quit':
            break

        preprocessed_question = preprocess_question(question)
        print(f"Processed question: {preprocessed_question}")

        answer = get_gemini_response(preprocessed_question)
        print(f"Answer: {answer}")

if __name__ == "__main__":
    main()

