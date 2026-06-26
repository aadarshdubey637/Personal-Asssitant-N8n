import streamlit as st
import requests

st.title("🤝 Your Personal Assistant")
st.subheader("What can your personal assistant do?")
st.markdown("""
1. Answer questions on various topics.
2. Arrange Calendar events and meetings.
3. Read your emails and send replies, can even summarize them for you.
4. Manage your tasks and to-do lists.
5. Take quick notes for you.
6. Track your expenses and budgeting.
""")

st.subheader("💬 Chat with your assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_message = st.chat_input()

if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)
    st.session_state.messages.append({"role": "user", "content": user_message})

    try:
        response = requests.post(
            "http://localhost:5678/webhook/102c87b4-7b09-4118-9fb5-c44648e41364",
            params={"message": user_message},
            timeout=120,
        )
        response.raise_for_status()

        if not response.text.strip():
            ai_response = "⚠️ Assistant ne koi response nahi diya. N8n Executions tab check karein."
        else:
            data = response.json()
            if isinstance(data, list) and data and "output" in data[0]:
                ai_response = data[0]["output"]
            elif isinstance(data, dict) and "output" in data:
                ai_response = data["output"]
            else:
                ai_response = str(data)

    except requests.exceptions.ConnectionError:
        ai_response = "⚠️ n8n server se connect nahi ho paa raha. Check ki n8n chal raha hai."
    except requests.exceptions.Timeout:
        ai_response = "⚠️ Request timeout ho gaya. Dobara try karein."
    except Exception as e:
        ai_response = f"⚠️ Error: {e}"

    with st.chat_message("assistant"):
        st.markdown(ai_response)
    st.session_state.messages.append({"role": "assistant", "content": ai_response})