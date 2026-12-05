import tkinter as tk

root = tk.Tk()
root.title("Employee Management")
root.geometry("900x550")

# Left-side navigation area
sidebar = tk.Frame(root, width=200, bg="lightgray")
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

 # Right-side area where screens will appear
content_frame = tk.Frame(root, bg="white")
content_frame.pack(side="right", fill="both", expand=True)

employee_button = tk.Button(sidebar, text="Employee")
developer_button = tk.Button(sidebar, text="Developer")
manager_button = tk.Button(sidebar, text="Manager")

employee_button.pack(fill="x", padx=12, pady=12)
developer_button.pack(fill="x", padx=12, pady=12)
manager_button.pack(fill="x", padx=12, pady=12)

def clear_content():
    for widget in content_frame.winfo_children():
        widget.destroy()

def show_employee():
    clear_content()
    title = tk.Label(
        content_frame,
        text="Employee Section",
        font=("Arial", 22),
        bg="white"
    )
    title.pack(pady=50)

def show_developer():
      clear_content()
      title = tk.Label(
          content_frame,
          text="Developer Section",
          font=("Arial", 22),
          bg="white"
     )
      title.pack(pady=50)

def show_manager():
    clear_content()
    title = tk.Label(
        content_frame,
        text="Manager Section",
        font=("Arial", 22),
        bg="white"
    )
    title.pack(pady=50)

employee_button.config(command=show_employee)
developer_button.config(command=show_developer)
manager_button.config(command=show_manager)

root.mainloop()
    