import streamlit as st
import google.generativeai as genai

st.title("ChemAI Assistant")

# API Key Input
api_key = st.text_input("Enter Gemini API Key", type="password")

# User Question
user_input = st.text_area("Enter your chemistry question")

# Generate Button
if st.button("Generate"):
    if api_key and user_input:
        try:
            # Configure API
            genai.configure(api_key=api_key)

            # Use a supported model
            model = genai.GenerativeModel("gemini-2.5-flash")

            # Generate response
            response = model.generate_content(user_input)

            st.subheader("Answer:")
            st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter both API key and question.")