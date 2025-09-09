import tkinter as tk
from tkinter import messagebox
import json
import os

class ToDoListApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("400x400")

        #color
        self.root.configure(bg="lightblue")

        # File to save tasks
        self.data_file = "tasks.json"

        # Entry box
        self.task_entry = tk.Entry(root, width=30, font=("Arial", 12))
        self.task_entry.pack(pady=10)

        # Buttons
        add_button = tk.Button(root, text="Add Task", command=self.add_task)
        add_button.pack(pady=5)

        delete_button = tk.Button(root, text="Delete Task", command=self.delete_task)
        delete_button.pack(pady=5)

        save_button = tk.Button(root, text="Save Tasks", command=self.save_tasks)
        save_button.pack(pady=5)

        # Task Listbox
        self.task_listbox = tk.Listbox(root, width=40, height=10, selectmode=tk.SINGLE, font=("Arial", 12))
        self.task_listbox.pack(pady=10)

        # Load tasks from file if exists
        self.load_tasks()

    def add_task(self):
        task = self.task_entry.get()
        if task:
            self.task_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter a task!")

    def delete_task(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
            self.task_listbox.delete(selected_index)
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to delete!")

    def save_tasks(self):
        tasks = self.task_listbox.get(0, tk.END)
        with open(self.data_file, "w") as f:
            json.dump(tasks, f)
        messagebox.showinfo("Saved", "Tasks saved successfully!")

    def load_tasks(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                tasks = json.load(f)
                for task in tasks:
                    self.task_listbox.insert(tk.END, task)
    
    def exit_app(self):
        self.root.quit()

# Main program
if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoListApp(root)
    root.mainloop()
