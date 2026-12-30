
import streamlit as st
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="AI Customer Support Chatbot")

st.title("🤖 AI Customer Support Chatbot")
st.write("Welcome to Smart Shopping Store!")

with open("faqs.json", "r") as file:
    faq = json.load(file)

questions = [
    "How can I track my order?",
    "How can I request a refund?",
    "I want my money back",
    "I need a refund",
    "Please return my money",
    "What payment methods are accepted?",
    "How can I return a product?",
    "Where can I find product details?"
]

answers = [
    faq["order"],
    faq["refund"],
    faq["refund"],
    faq["refund"],
    faq["refund"],
    faq["payment"],
    faq["return"],
    faq["product"]
]

user_question = st.text_input("Ask your question here:")

if user_question:
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(
        questions + [user_question]
    )

    similarity = cosine_similarity(
        vectors[-1], vectors[:-1]
    )

    best_match = similarity.argmax()
    score = similarity[0][best_match]

    if score > 0.15:
        st.success(answers[best_match])
    else:
        st.info(
            "Sorry, please contact support@smartshopping.com"
        )

st.write("---")
st.write("Customer Support: Monday to Saturday, 9 AM to 6 PM")

