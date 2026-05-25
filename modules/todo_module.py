import streamlit as st

def render_todo():
    st.subheader("Daily Top 3 To-Do")
    
    if 'todos' not in st.session_state:
        st.session_state.todos = [
            {"text": "Task 1", "done": False},
            {"text": "Task 2", "done": False},
            {"text": "Task 3", "done": False}
        ]
        
    for i in range(3):
        col1, col2 = st.columns([1, 8])
        with col1:
            done = st.checkbox(f"Task {i+1} done", key=f"check_{i}", value=st.session_state.todos[i]["done"], label_visibility="collapsed")
            st.session_state.todos[i]["done"] = done
        with col2:
            text = st.text_input(f"Task {i+1} text", key=f"text_{i}", value=st.session_state.todos[i]["text"], label_visibility="collapsed")
            st.session_state.todos[i]["text"] = text
