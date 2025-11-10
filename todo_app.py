# todo_app.py

import streamlit as st
import json
import os

# --- Configuration ---
TASKS_FILE = "tasks.json"

# --- Page Setup ---
st.set_page_config(
    page_title="To-Do List App",
    page_icon="✅",
    layout="centered"
)

# --- File Handling Functions ---

def load_tasks():
    """Load tasks from the JSON file."""
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            # Handle case where file is empty or corrupted
            return []
    return []

def save_tasks(tasks):
    """Save the current list of tasks to the JSON file."""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

# --- Main App ---

st.title("✅ My To-Do List")
st.write("A simple app to keep track of your tasks, with persistent file storage.")

# Load existing tasks from the file
tasks = load_tasks()

# --- Section to Add a New Task ---
st.header("Add a New Task")

with st.form("new_task_form", clear_on_submit=True):
    new_task_text = st.text_input("Enter your task here:")
    submitted = st.form_submit_button("Add Task")
    
    if submitted and new_task_text:
        # Create a new task dictionary
        new_task = {"text": new_task_text, "completed": False}
        tasks.append(new_task)
        save_tasks(tasks)
        st.success(f"Added task: '{new_task_text}'")
        # No need for st.rerun() here as Streamlit's form handling re-runs the script

# --- Section to Display Tasks ---
st.divider()
st.header("Your Tasks")

if not tasks:
    st.info("You have no tasks yet. Add one above!")
else:
    # Use enumerate to get both the index and the task
    for index, task in enumerate(tasks):
        # Create a unique key for each widget to prevent conflicts
        task_key = f"task_{index}"
        
        col1, col2 = st.columns([0.1, 0.9]) # Column for checkbox and text/button
        
        with col1:
            # Checkbox to mark task as complete
            is_completed = st.checkbox("", value=task["completed"], key=f"check_{task_key}")
        
        with col2:
            # Display task text with a strikethrough if completed
            if is_completed:
                st.markdown(f"<span style='text-decoration: line-through; color: grey;'>{task['text']}</span>", unsafe_allow_html=True)
            else:
                st.write(task['text'])
        
        # Update the task's completion status if the checkbox state changed
        if is_completed != task["completed"]:
            tasks[index]["completed"] = is_completed
            save_tasks(tasks)
            st.rerun() # Rerun to instantly apply the strikethrough style

# --- Section to Delete Completed Tasks ---
st.divider()
if any(task["completed"] for task in tasks): # Check if there are any completed tasks
    if st.button("Delete Completed Tasks", type="primary"):
        # Create a new list containing only the uncompleted tasks
        uncompleted_tasks = [task for task in tasks if not task["completed"]]
        save_tasks(uncompleted_tasks)
        st.success("Successfully removed all completed tasks!")
        st.rerun() # Rerun to refresh the list