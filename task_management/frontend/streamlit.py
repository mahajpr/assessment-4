import streamlit as st
import requests

if "token" not in st.session_state:
    st.session_state.token = None

menu = st.sidebar.selectbox("Menu", ["Login", "Signup", "Tasks"])

if menu == "Login":
    st.title("Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        response = requests.post(
            "http://127.0.0.1:8000/login",
            json={"email": email, "password": password}
        )

        if response.status_code == 200:
            st.session_state.token = response.json()["access_token"]
            st.success("Logged in successfully")
        else:
            st.error("Invalid credentials")

-
if menu == "Signup":
    st.title("Signup")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Signup"):
        requests.post(
            "http://127.0.0.1:8000/signup",
            json={"name": name, "email": email, "password": password}
        )
        st.success("Account created")


if menu == "Tasks":
    if not st.session_state.token:
        st.warning("Please login first")
        st.stop()

    headers = {
        "Authorization": f"Bearer {st.session_state.token}"
    }

    st.title("My Tasks")

    with st.form("create_task"):
        title = st.text_input("Title")
        desc = st.text_area("Description")
        due = st.date_input("Due Date")
        priority = st.selectbox("Priority", ["Low", "Medium", "High"])
        submit = st.form_submit_button("Create Task")

    if submit:
        requests.post(
            "http://127.0.0.1:8000/tasks",
            headers=headers,
            json={
                "title": title,
                "description": desc,
                "due_date": due,
                "priority": priority
            }
        )
        st.success("Task added")

    tasks = requests.get(
        "http://127.0.0.1:8000/tasks",
        headers=headers
    ).json()

    for t in tasks:
        st.write(f"### {t['title']} ({t['priority']})")
        st.write(t["description"])
        st.write("Due:", t["due_date"], "Status:", t["status"])

        if st.button("Delete", key=t["id"]):
            requests.delete(
                f"http://127.0.0.1:8000/tasks/{t['id']}",
                headers=headers
            )
            st.experimental_rerun()
