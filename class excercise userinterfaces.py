# Author: Md Tahseenur Rahman
# Course: COSC 1100
# Exercise: Class Exercise - User Interfaces (Passing Cars / Speed Differences)

import tkinter as tk
from tkinter import messagebox


def calculate_time_saved():
    try:
        current_speed = float(entry_current.get())
        desired_speed = float(entry_desired.get())
        distance = float(entry_distance.get())

        if current_speed <= 0 or desired_speed <= 0 or distance <= 0:
            messagebox.showwarning("Invalid Input", "Enter values greater than 0.")
            return

        if desired_speed <= current_speed:
            label_result.config(text="Desired speed must be higher than current speed.")
            return

        time_current_hrs = distance / current_speed
        time_desired_hrs = distance / desired_speed
        minutes_saved = (time_current_hrs - time_desired_hrs) * 60

        label_result.config(text=f"Arrive {minutes_saved:.1f} minutes faster")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")


def reset_form():
    entry_current.delete(0, tk.END)
    entry_desired.delete(0, tk.END)
    entry_distance.delete(0, tk.END)
    label_result.config(text="Time saved will appear here")
    entry_current.focus_set()


def close_app():
    root.destroy()


root = tk.Tk()
root.title("COSC 1100 - Passing Cars Speed Difference")
root.geometry("420x220")

tk.Label(root, text="Current Speed (km/h):").grid(row=0, column=0, padx=10, pady=8, sticky="e")
entry_current = tk.Entry(root)
entry_current.grid(row=0, column=1, padx=10, pady=8)

tk.Label(root, text="Desired Speed (km/h):").grid(row=1, column=0, padx=10, pady=8, sticky="e")
entry_desired = tk.Entry(root)
entry_desired.grid(row=1, column=1, padx=10, pady=8)

tk.Label(root, text="Distance (km):").grid(row=2, column=0, padx=10, pady=8, sticky="e")
entry_distance = tk.Entry(root)
entry_distance.grid(row=2, column=1, padx=10, pady=8)

tk.Button(root, text="Calculate", command=calculate_time_saved).grid(row=3, column=0, padx=10, pady=12)
tk.Button(root, text="Reset", command=reset_form).grid(row=3, column=1, padx=10, pady=12)
tk.Button(root, text="Exit", command=close_app).grid(row=3, column=2, padx=10, pady=12)

label_result = tk.Label(root, text="Time saved will appear here")
label_result.grid(row=4, column=0, columnspan=3, padx=10, pady=10)

entry_current.focus_set()
root.mainloop()