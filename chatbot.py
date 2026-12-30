import streamlit as st
import json

st.set_page_config(page_title="Customer Support Chatbot")

st.title("AI Customer Support Chatbot")
st.write("Welcome to Smart Shopping Store!")

with open("faqs.json") as f:
    faq = json.load(f)

st.write("How can I help you?")

choice = st.selectbox(
    "Select your question",
    ["Greeting", "Order Support", "Payment Support",
     "Return", "Refund", "Product Information"]
)

if choice == "Greeting":
    st.success(faq["greeting"])

elif choice == "Order Support":
    st.info(faq["order"])

elif choice == "Payment Support":
    st.info(faq["payment"])

elif choice == "Return":
    st.info(faq["return"])

elif choice == "Refund":
    st.info(faq["refund"])

elif choice == "Product Information":
    st.info(faq["product"])

st.write("Thank you for visiting!")
