import tkinter as tk


# ============================================================
# TASK FUNCTIONS
# ============================================================

def add_task():
    """
    Adds a new task to the task list.

    @return None
    """

    # Get the text entered by the user.
    task = entry.get()

    # Only add the task if the input is not empty.
    if task != "":
        # Add the task to the end of the Listbox.
        listbox.insert(tk.END, task)

        # Clear the input box after adding the task.
        entry.delete(0, tk.END)


def update_task():
    """
    Updates the selected task with new text.

    @return None
    """

    # Get the position of the selected task.
    selected = listbox.curselection()

    # Continue only if a task has been selected.
    if selected:
        # Get the new task from the input box.
        task = entry.get()

        # Make sure the new task is not empty.
        if task != "":
            # Remove the old task.
            listbox.delete(selected[0])

            # Add the new task at the same position.
            listbox.insert(selected[0], task)

            # Clear the input box.
            entry.delete(0, tk.END)


def delete_task():
    """
    Deletes the selected task from the task list.

    @return None
    """

    # Get the position of the selected task.
    selected = listbox.curselection()

    # Continue only if a task has been selected.
    if selected:
        # Remove the selected task from the Listbox.
        listbox.delete(selected[0])


# ============================================================
# MAIN WINDOW
# ============================================================

# Create the main application window.
window = tk.Tk()

# Set the title displayed at the top of the window.
window.title("Focus - To-Do App")

# Set the size of the application window.
window.geometry("500x600")

# Set the main background color.
window.config(bg="#0F172A")


# ============================================================
# HEADER
# ============================================================

# Create the main title.
title = tk.Label(
    window,
    text="FOCUS",
    font=("Arial", 28, "bold"),
    bg="#0F172A",
    fg="#F8FAFC"
)

title.pack(pady=(30, 5))


# Create a subtitle.
subtitle = tk.Label(
    window,
    text="Get things done, one task at a time.",
    font=("Arial", 11),
    bg="#0F172A",
    fg="#94A3B8"
)

subtitle.pack(pady=(0, 25))


# ============================================================
# INPUT AREA
# ============================================================

# Create a frame to hold the task input.
input_frame = tk.Frame(
    window,
    bg="#1E293B",
    padx=20,
    pady=20
)

input_frame.pack(padx=40, fill="x")


# Create the Entry widget.
entry = tk.Entry(
    input_frame,
    font=("Arial", 13),
    bg="#334155",
    fg="#F8FAFC",
    insertbackground="white",
    relief="flat"
)

entry.pack(fill="x", ipady=8)


# Create the Add button.
add_button = tk.Button(
    input_frame,
    text="+  ADD TASK",
    font=("Arial", 11, "bold"),
    bg="#6366F1",
    fg="white",
    activebackground="#4F46E5",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=add_task
)

add_button.pack(pady=(15, 0), fill="x", ipady=6)


# ============================================================
# TASK SECTION
# ============================================================

# Create a label for the task section.
task_title = tk.Label(
    window,
    text="YOUR TASKS",
    font=("Arial", 11, "bold"),
    bg="#0F172A",
    fg="#CBD5E1"
)

task_title.pack(anchor="w", padx=40, pady=(30, 10))


# Create the Listbox.
listbox = tk.Listbox(
    window,
    font=("Arial", 12),
    bg="#1E293B",
    fg="#F8FAFC",
    selectbackground="#6366F1",
    selectforeground="white",
    relief="flat",
    highlightthickness=0
)

listbox.pack(
    padx=40,
    fill="both",
    expand=True
)


# ============================================================
# ACTION BUTTONS
# ============================================================

# Create a frame for the Update and Delete buttons.
button_frame = tk.Frame(
    window,
    bg="#0F172A"
)

button_frame.pack(
    padx=40,
    pady=20,
    fill="x"
)


# Create the Update button.
update_button = tk.Button(
    button_frame,
    text="UPDATE",
    font=("Arial", 10, "bold"),
    bg="#F59E0B",
    fg="white",
    activebackground="#D97706",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=update_task
)

update_button.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 5),
    ipady=7
)


# Create the Delete button.
delete_button = tk.Button(
    button_frame,
    text="DELETE",
    font=("Arial", 10, "bold"),
    bg="#EF4444",
    fg="white",
    activebackground="#DC2626",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=delete_task
)

delete_button.pack(
    side="right",
    fill="x",
    expand=True,
    padx=(5, 0),
    ipady=7
)


# ============================================================
# APPLICATION LOOP
# ============================================================

# Start the Tkinter event loop.
# This keeps the window open and waits for user actions.
window.mainloop()
