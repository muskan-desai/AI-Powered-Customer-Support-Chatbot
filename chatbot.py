import streamlit as st
import json
from difflib import get_close_matches

st.set_page_config(page_title="AI Customer Support Chatbot")

st.title("🤖 AI Customer Support Chatbot")
st.write("Welcome to Smart Shopping Store!")

with open("faqs.json", "r") as file:
    faq = json.load(file)

st.subheader("How can I help you?")

question = st.text_input("Ask your question here:")

if question:
    question = question.lower().strip()

    answer = None

    for key, value in faq.items():
        if key in ["greeting", "order", "payment", "refund", "return", "product"]:
            if key in question:
                answer = value
                break

    if answer is None:
        answers = list(faq.values())
        questions = list(faq.keys())

        match = get_close_matches(
            question, questions, n=1, cutoff=0.3
        )

        if match:
            answer = faq[match[0]]

    if answer:
        st.success(answer)
    else:
        st.info("Sorry, please contact support@smartshopping.com for help.")

st.write("---")
st.write("Customer Support: Monday to Saturday, 9 AM to 6 PM")
