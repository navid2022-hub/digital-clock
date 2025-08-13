import tkinter as tk
import time

def update_time():
    current_time = time.strftime("%H:%M:%S")  # Format: Hour:Minute:Second
    label.config(text=current_time)
    root.after(1000, update_time)  # Update every 1 second

root = tk.Tk()
root.title("Digital Clock")

label = tk.Label(root, font=("Helvetica", 48), bg="black", fg="cyan")
label.pack()

update_time()
root.mainloop()
