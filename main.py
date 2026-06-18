import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv
import os
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model=genai.GenerativeModel("gemini-2.5-flash")
st.title("AI Customer Support Bot")
user_input=st.text_input("Ask your question")
if st.button("Send"):
    if user_input:
        response=model.generate_content(
            f"""You are a professional customer support agent for an e-commerce company.
            Always be polite, short, and helpful.
            If you don't know, say you will escalate to human support.: {user_input}"""
        )
        st.write("Bot:",response.text)