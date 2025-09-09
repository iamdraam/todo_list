# app.py
import streamlit as st

st.title("My To-Do List App")

# Initialize session state for tasks
if 'tasks' not in st.session_state:
    st.session_state.tasks = []

if 'edit_index' not in st.session_state:
    st.session_state.edit_index = None

# Input for new task or editing
if st.session_state.edit_index is None:
    new_task = st.text_input("Add a new task:")
else:
    new_task = st.text_input("Edit task:", value=st.session_state.tasks[st.session_state.edit_index])

# Add or update task
if st.session_state.edit_index is None:
    if st.button("Add Task") and new_task:
        st.session_state.tasks.append(new_task)
else:
    if st.button("Update Task") and new_task:
        st.session_state.tasks[st.session_state.edit_index] = new_task
        st.session_state.edit_index = None

# Display tasks with Edit and Delete options
for i, task in enumerate(st.session_state.tasks):
    col1, col2, col3 = st.columns([5, 1, 1])
    col1.write(f"{i+1}. {task}")
    
    if col2.button("Edit", key=f"edit_{i}"):
        st.session_state.edit_index = i
        st.experimental_rerun()
    
    if col3.button("Delete", key=f"delete_{i}"):
        st.session_state.tasks.pop(i)
        st.experimental_rerun()
