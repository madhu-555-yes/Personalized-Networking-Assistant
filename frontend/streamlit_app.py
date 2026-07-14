import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Personalized Networking Assistant",
    page_icon="🤝",
    layout="wide"
)

st.title("🤝 Personalized Networking Assistant")

st.write(
    "Generate personalized networking conversation starters using AI."
)

st.divider()

event_name = st.text_input("Event Name")

event_description = st.text_area(
    "Event Description",
    height=180
)

attendee_profile = st.text_input(
    "Your Interests / Profile"
)

# -----------------------------
# Analyze Event
# -----------------------------

if st.button("Analyze Event"):

    if not event_name or not event_description:

        st.error("Please fill all required fields.")

    else:

        try:

            response = requests.post(
                f"{API_URL}/event/analyze",
                json={
                    "event_name": event_name,
                    "event_description": event_description
                }
            )

            if response.status_code == 200:

                result = response.json()

                st.session_state["themes"] = result["extracted_themes"]

                st.success("✅ Themes Extracted")

                st.write(result["extracted_themes"])

            else:

                st.error(f"❌ Status Code: {response.status_code}")
                st.json(response.json())

        except Exception as e:

            st.error("❌ Could not connect to FastAPI backend.")
            st.write(str(e))


# -----------------------------
# Generate Conversation
# -----------------------------

if st.button("Generate Conversation"):

    if "themes" not in st.session_state or not st.session_state["themes"]:

        st.error("Please analyze event first")

    elif not attendee_profile:

        st.error("Please enter attendee profile")

    else:

        response = requests.post(
            f"{API_URL}/conversation/generate",
            json={
                "event_name": event_name,
                "attendee_profile": attendee_profile,
                "extracted_themes": st.session_state["themes"]
            }
        )

        st.write(response.json())