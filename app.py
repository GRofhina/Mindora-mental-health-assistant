import streamlit as st
from datetime import date
import random
import json
from pathlib import Path

st.set_page_config(page_title="Mindora | Mental Wellness Assistant", page_icon="🌿", layout="wide")

DATA_FILE = Path("mood_entries.json")

st.markdown("""
<style>
    .main {background: #f7faf8;}
    .hero {padding: 1.5rem 1.8rem; border-radius: 18px; background: linear-gradient(120deg,#e1f3eb,#edf3ff); margin-bottom: 1rem;}
    .hero h1 {color:#174b3b; margin-bottom:.2rem;}
    .small-note {color:#5c6b65; font-size:.92rem;}
    div.stButton > button {border-radius: 10px; border: 1px solid #b8d8c9;}
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi, I'm Mindora 🌿. I'm here to offer supportive wellness ideas. What's on your mind today?"}
    ]

def load_entries():
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return []
    return []

def save_entries(entries):
    DATA_FILE.write_text(json.dumps(entries, indent=2), encoding="utf-8")


def supportive_reply(message):
    text = message.lower().strip()

    crisis_terms = [
        "suicide", "kill myself", "end my life", "hurt myself",
        "self harm", "self-harm", "don't want to live",
        "do not want to live"
    ]

    if any(term in text for term in crisis_terms):
        return (
            "I'm really sorry you're facing something this painful. "
            "You deserve immediate, real-world support. If you may act "
            "on these thoughts or are in immediate danger, contact your "
            "local emergency service or go to the nearest emergency "
            "department. If possible, tell someone you trust and stay "
            "with them. In India, call Tele-MANAS at 14416. "
            "I'm an automated wellness tool and cannot provide emergency care."
        )

    if any(w in text for w in ["listen to me", "hear me", "are you there"]):
        return (
            "Of course! I'm here to listen without judging you. "
            "Take your time and share whatever is on your mind. "
            "What would you like to talk about?"
        )

    if text in ["yes", "yeah", "sure", "yes please", "okay", "ok"]:
        return (
            "Of course! 😊 Would you prefer to tell me more about "
            "what you're feeling, or would you like to try a short "
            "breathing exercise first?"
        )

    if any(w in text for w in ["anxious", "anxiety", "panic", "nervous", "worried"]):
        return (
            "I understand that anxiety can feel overwhelming. "
            "Try breathing in gently for 4 counts and out for 6. "
            "What do you think is making you feel this way?"
        )

    if any(w in text for w in ["sad", "lonely", "down", "depressed", "upset", "cry"]):
        return (
            "I'm sorry you're feeling this way. Your feelings matter, "
            "and you don't have to figure everything out right now. "
            "Would you like to share what happened?"
        )

    if any(w in text for w in ["stress", "overwhelmed", "pressure", "tired"]):
        return (
            "It sounds like things have been difficult lately. "
            "Let's take things one step at a time. What is one thing "
            "that has been bothering you the most?"
        )

    if any(w in text for w in ["sleep", "insomnia", "can't sleep", "cannot sleep"]):
        return (
            "Having trouble sleeping can be frustrating. Try dimming "
            "the lights, putting away your phone, and relaxing your "
            "body. Has this been happening frequently?"
        )

    if any(w in text for w in ["thank", "thanks"]):
        return (
            "You're very welcome! 🌿 I'm glad you reached out. "
            "Remember to take care of yourself."
        )

    if any(w in text for w in ["hello", "hi", "hey"]):
        return (
            "Hey there! 🌸 It's lovely to hear from you. "
            "How are you feeling today?"
        )

    if any(w in text for w in ["happy", "excited", "great", "good"]):
        return (
            "That's wonderful to hear! 😊 What's something that "
            "made your day a little brighter?"
        )

    return (
        "Thank you for opening up to me. I'm here to listen. "
        "Could you tell me a little more about what you're experiencing? "
        "Sometimes putting our feelings into words can help."
    )

page = st.sidebar.radio("Navigate", ["Home & Chat", "Mood Tracker", "Breathing Exercise", "Wellness Toolkit", "About"])
st.sidebar.markdown("---")
st.sidebar.caption("A student wellness project. Not a medical or emergency service.")

if page == "Home & Chat":
    st.markdown('<div class="hero"><h1>🌿 Mindora</h1><p>Your friendly mental wellness companion</p><p class="small-note">A calm space to reflect, track your mood, and explore healthy coping habits.</p></div>', unsafe_allow_html=True)
    st.info("Mindora offers general emotional-wellness support. It does not diagnose conditions or replace professional care.")
    st.subheader("💬 Talk it out")
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    prompt = st.chat_input("Write what's on your mind...")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        reply = supportive_reply(prompt)
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()
    if st.button("Clear conversation"):
        st.session_state.messages = [{"role": "assistant", "content": "Hi, I'm Mindora 🌿. What's on your mind today?"}]
        st.rerun()

elif page == "Mood Tracker":
    st.markdown('<div class="hero"><h1>📔 Mood Tracker</h1><p>Notice patterns without judging yourself.</p></div>', unsafe_allow_html=True)
    mood_options = ["😊 Happy", "🙂 Good", "😐 Okay", "😟 Anxious", "😢 Sad", "😣 Stressed", "😴 Tired"]
    with st.form("mood_form"):
        chosen = st.selectbox("How are you feeling today?", mood_options)
        note = st.text_area("Optional note (avoid including highly personal or identifying details)", max_chars=300)
        submitted = st.form_submit_button("Save mood")
    if submitted:
        entries = load_entries()
        entries.append({"date": str(date.today()), "mood": chosen, "note": note})
        save_entries(entries)
        st.success("Your mood entry has been saved on this device.")
    entries = load_entries()
    if entries:
        st.subheader("Your recent entries")
        for entry in reversed(entries[-10:]):
            st.write(f"**{entry['date']}** — {entry['mood']}")
            if entry.get("note"):
                st.caption(entry["note"])
        if st.button("Delete all mood entries"):
            save_entries([])
            st.success("Mood history deleted.")
            st.rerun()
    else:
        st.caption("No entries yet. Add your first mood check-in above.")

elif page == "Breathing Exercise":
    st.markdown('<div class="hero"><h1>🌬️ Breathing Exercise</h1><p>A simple paced-breathing practice.</p></div>', unsafe_allow_html=True)
    st.write("Try this gentle 1-minute pattern. Stop if you feel dizzy or uncomfortable, and breathe normally.")
    st.markdown("### 4–4–6 breathing")
    st.markdown("""
    1. **Breathe in** gently for 4 seconds.
    2. **Hold** comfortably for 4 seconds (skip the hold if uncomfortable).
    3. **Breathe out** slowly for 6 seconds.
    4. Repeat for a few rounds at your own pace.
    """)
    st.info("There is no need to force a deep breath. Comfortable, natural breathing is enough.")
    if st.button("Show me a calming reminder"):
        st.success(random.choice([
            "You can take this one moment at a time.",
            "Relax your shoulders and unclench your jaw.",
            "A small pause is still progress.",
            "You don't need to have everything figured out right now."
        ]))

elif page == "Wellness Toolkit":
    st.markdown('<div class="hero"><h1>🌱 Wellness Toolkit</h1><p>Small ideas that may support everyday wellbeing.</p></div>', unsafe_allow_html=True)
    st.subheader("Daily affirmations")
    affirmations = [
        "I can take things one step at a time.",
        "My feelings are valid, and they can change.",
        "Rest is a meaningful part of caring for myself.",
        "I am allowed to ask for support.",
        "Progress does not have to be perfect."
    ]
    if st.button("Get an affirmation"):
        st.success(random.choice(affirmations))
    st.subheader("Quick self-care ideas")
    st.markdown("""
    - Drink a glass of water.
    - Take a short walk or stretch gently.
    - Step away from screens for a few minutes.
    - Write down one thing on your mind.
    - Connect with a friend, family member, or trusted person.
    - Break a large task into a small first step.
    """)
    st.subheader("Stress reset")
    st.markdown("""
    **Pause → Notice → Choose**
    1. Pause for a moment.
    2. Notice what you are feeling and where you feel tension.
    3. Choose one manageable action you can take next.
    """)

else:
    st.markdown('<div class="hero"><h1>ℹ️ About Mindora</h1><p>Project overview and responsible-use information.</p></div>', unsafe_allow_html=True)
    st.write("""
    **Mindora – Mental Health Assistant** is a beginner-friendly mental wellness web application built with Python and Streamlit.

    **Purpose:** To provide a supportive space for reflection and introduce simple self-care activities.

    **Modules:** Supportive chatbot, mood tracker, breathing exercise, affirmations, and wellness tips.

    **Technology:** Python, Streamlit, JSON file storage.

    **Limitations:** The chatbot uses simple keyword-based responses. It is not an AI diagnostic system, therapist, or crisis service. Mood entries are stored locally in a JSON file and are not encrypted. Do not enter sensitive personal information.
    """)
    st.warning("If you are in immediate danger, contact local emergency services or visit the nearest emergency department. In India, Tele-MANAS can be reached at 14416.")
    st.caption("Developed as an educational internship project.")
