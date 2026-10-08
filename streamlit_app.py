import streamlit as st

from app.assistant import GeminiAssistant


# ---------------------------------------
# Page configuration
# ---------------------------------------

st.set_page_config(
    page_title="Gemini AI Assistant",
    page_icon="🤖",
    layout="centered"
)


# ---------------------------------------
# Header
# ---------------------------------------

st.title("🤖 Gemini AI Assistant")

st.caption(
    "AI assistant with conversation memory and real-time information."
)


# ---------------------------------------
# Initialize assistant
# ---------------------------------------

if "assistant" not in st.session_state:
    st.session_state.assistant = GeminiAssistant()


assistant = st.session_state.assistant


# ---------------------------------------
# Sidebar
# ---------------------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    st.write("Conversation")

    if st.button("🗑️ Clear Conversation", use_container_width=True):

        assistant.memory.clear()

        st.rerun()


# ---------------------------------------
# Display conversation history
# ---------------------------------------

for message in assistant.memory.get_history():

    role = message["role"]

    with st.chat_message(role):
        st.markdown(message["content"])


# ---------------------------------------
# Chat input
# ---------------------------------------

user_input = st.chat_input(
    "Ask Gemini something..."
)


# ---------------------------------------
# Process user message
# ---------------------------------------

if user_input:

    # Display user message immediately
    with st.chat_message("user"):
        st.markdown(user_input)

    # Determine query type
    query_type = assistant.router.route(user_input)

    # Select appropriate status message
    if query_type == "bitcoin":
        status_message = "₿ Fetching live Bitcoin data..."

    elif query_type == "weather":
        status_message = "🌤️ Fetching live Mumbai weather..."

    elif query_type == "web":
        status_message = "🌐 Searching the web..."

    else:
        status_message = "🧠 Thinking..."

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner(status_message):

            try:

                response = assistant.ask(user_input)

                st.markdown(response)

                # Display real-time data provider
                if assistant.last_data_source:

                    st.caption(
                        f"🔄 Real-time data source: "
                        f"{assistant.last_data_source}"
                    )

                # Display web search sources
                if query_type == "web" and assistant.last_sources:

                    with st.expander("🌐 Sources"):

                        for index, source in enumerate(
                            assistant.last_sources,
                            start=1
                        ):

                            title = source.get(
                                "title",
                                "Unknown title"
                            )

                            url = source.get(
                                "url",
                                ""
                            )

                            content = source.get(
                                "content",
                                ""
                            )

                            st.markdown(
                                f"**{index}. [{title}]({url})**"
                            )

                            if content:
                                st.caption(
                                    content[:300]
                                )

            except Exception as e:

                st.error(
                    f"Something went wrong: {e}"
                )