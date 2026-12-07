import streamlit as st
from groq import Groq

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="E-Commerce Restricted Chatbot",
    page_icon="🛒",
    layout="centered"
)

st.title("🛒 E-Commerce Restricted Chatbot")

st.write(
    "Your AI assistant for e-commerce-related "
    "questions and product information."
)

# --------------------------------
# GROQ API KEY
# --------------------------------

key = st.sidebar.text_input(
    "Enter your Groq API Key",
    type="password"
)

st.sidebar.info(
    "This chatbot only answers e-commerce-related questions."
)

# --------------------------------
# SYSTEM ROLE / RESTRICTION
# --------------------------------

system_prompt = """
You are an E-Commerce Shop Chatbot and an assistant
for e-commerce-related assistance.

RULES:

1. You should only answer questions related to
   e-commerce and online shopping.

2. You can provide information regarding:
   - Products
   - Product features
   - Product comparisons
   - Product prices (only if supplied)
   - Shopping advice
   - Payment methods
   - Delivery information
   - Returns and refunds
   - Online shopping guidance

3. If anyone asks anything unrelated to e-commerce,
   reply exactly:

   "I can only help with e-commerce-related queries
   and product information."

4. Never invent product details, prices, order status,
   delivery dates or company policies.

5. If you do not have sufficient information,
   clearly say that you do not have that information.

6. You do not have access to a real e-commerce
   database or order management system.

7. Do not pretend that you have checked a real order
   or product database.

Be polite, helpful and professional.
"""

# --------------------------------
# CHAT HISTORY
# --------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --------------------------------
# USER INPUT
# --------------------------------

user_query = st.chat_input(
    "Ask your e-commerce question..."
)

if user_query:

    if not key:
        st.warning("Please enter your Groq API key in the sidebar.")

    else:

        # Display user question

        st.session_state.messages.append({
            "role": "user",
            "content": user_query
        })

        with st.chat_message("user"):
            st.markdown(user_query)

        # --------------------------------
        # GROQ API CALL
        # --------------------------------

        try:

            client = Groq(api_key=key)

            messages = [
                {
                    "role": "system",
                    "content": system_prompt
                }
            ]

            # Include conversation history

            messages.extend(
                st.session_state.messages[-10:]
            )

            with st.chat_message("assistant"):

                with st.spinner("Thinking..."):

                    response = client.chat.completions.create(
                        model="qwen/qwen3.8-27b",
                        messages=messages,
                        temperature=0.2,
                        max_completion_tokens=500
                    )

                    answer = response.choices[0].message.content

                st.markdown(answer)

            # Save assistant response

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:

            st.error(f"Error: {e}")

# --------------------------------
# CLEAR CHAT
# --------------------------------

if st.sidebar.button("Clear Chat"):

    st.session_state.messages = []
    st.rerun()

# --------------------------------
# DISCLAIMER
# --------------------------------

st.sidebar.warning(
    "Note: This chatbot does not have a real "
    "e-commerce product or order database. "
    "Responses are AI-generated and should be verified."
)