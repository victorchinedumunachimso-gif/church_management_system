import streamlit as st
import os
import json

# ------------------ FILES ------------------
USERS_FILE = "users.json"
DOWNLOADS_FILE = "downloads.json"
CBT_FILE = "cbt_questions.json"

# ------------------ HELPERS ------------------
def load_json(file, default):
    if not os.path.exists(file):
        with open(file, "w") as f:
            json.dump(default, f)
    with open(file, "r") as f:
        return json.load(f)

def save_json(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)

users = load_json(USERS_FILE, {})
downloads = load_json(DOWNLOADS_FILE, {})
cbt_questions = load_json(CBT_FILE, {})

# ------------------ LOGIN SYSTEM ------------------
st.sidebar.title("Student Login")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")


    if st.sidebar.button("Login / Register"):
        if username:
            users[username] = password
            save_json(USERS_FILE, users)
            st.session_state.logged_in = True
            st.session_state.user = username
            st.sidebar.success("Logged in successfully")
else:
    st.sidebar.success(f"Welcome {st.session_state.user}")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False

# Stop app if not logged in
if not st.session_state.logged_in:
    st.stop()

# ------------------ MAIN APP ------------------
st.title("📘 Past Question Papers Portal")

exam = st.selectbox("Select Exam", ["WAEC", "JAMB", "NECO"])
subject = st.selectbox("Select Subject", ["Maths", "English", "Biology"])
year = st.selectbox("Select Year", ["2020", "2021", "2022", "2023", "2024"])

file_path = f"question_papers/{exam}/{subject}/{year}.pdf"

# ------------------ DOWNLOAD TRACKING ------------------
if st.button("View / Download Question Paper"):
    if os.path.exists(file_path):
        downloads[file_path] = downloads.get(file_path, 0) + 1
        save_json(DOWNLOADS_FILE, downloads)

        with open(file_path, "rb") as f:
            st.download_button(
                label="Download PDF",
                data=f,
                file_name=f"{exam}_{subject}_{year}.pdf",
                mime="application/pdf"
            )
    else:
        st.error("Question paper not available.")

# ------------------ MOST DOWNLOADED ------------------
st.subheader("📊 Most Downloaded Papers")
if downloads:
    for paper, count in sorted(downloads.items(), key=lambda x: x[1], reverse=True)[:5]:
        st.write(f"{paper} → {count} downloads")

# ------------------ CBT PRACTICE (JAMB) ------------------
st.subheader("🧠 JAMB CBT Practice")

if exam == "JAMB" and subject in cbt_questions:
    q = cbt_questions[subject]
    st.write(q["question"])
    answer = st.radio("Choose answer", q["options"])

    if st.button("Submit Answer"):
        if answer == q["answer"]:
            st.success("Correct 🎉")
        else:
            st.error("Wrong ❌")
else:
    st.info("CBT available only for JAMB subjects.")
