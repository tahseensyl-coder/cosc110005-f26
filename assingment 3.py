# Author: Md Tahseenur Rahman
# Course: COSC 1100 - Intro to Programming
# Assignment 3: Pizza Cutting GUI Application

import math
import tkinter as tk
from idlelib.tooltip import Hovertip

MIN_DIAMETER = 6.0
MAX_DIAMETER = 36.0


def calculate_pizza(event=None):
    raw_diameter = diameter_entry.get().strip()

    # Check numeric input
    try:
        diameter = float(raw_diameter)
        if math.isnan(diameter) or math.isinf(diameter):
            raise ValueError
    except ValueError:
        message_label.config(text="ERROR: Please enter a numeric diameter.")
        slices_label.config(text="")
        area_label.config(text="")
        return

    # Check range
    if not (MIN_DIAMETER <= diameter <= MAX_DIAMETER):
        message_label.config(text="ERROR: Diameter must be between 6 and 36 inches.")
        slices_label.config(text="")
        area_label.config(text="")
        return

    # Determine slices and calculate areas
    if diameter < 8.0:
        slices = 4
    elif diameter < 12.0:
        slices = 6
    elif diameter < 14.0:
        slices = 8
    elif diameter < 16.0:
        slices = 10
    elif diameter < 20.0:
        slices = 12
    else:
        slices = 16

    radius = diameter / 2.0
    pizza_area = math.pi * (radius ** 2)
    slice_area = pizza_area / slices

    message_label.config(text="")
    slices_label.config(text=f'A {diameter:g}" pizza is cut into {slices} slices.')
    area_label.config(text=f'Each slice has an area of {slice_area:.2f}" squared.')


def clear_form(event=None):
    diameter_entry.delete(0, tk.END)
    message_label.config(text="")
    slices_label.config(text="")
    area_label.config(text="")
    diameter_entry.focus_set()


def exit_app(event=None):
    root.destroy()


root = tk.Tk()
root.title("Pizza Cutting Calculator")
root.configure(bg="#F3F4F6", padx=15, pady=15)

tk.Label(root, text='Diameter (6" - 36"):', bg="#F3F4F6", fg="#111827").grid(
    row=0, column=0, sticky="w", padx=(0, 8), pady=5
)

diameter_entry = tk.Entry(root, width=18, bg="#FFFFFF", fg="#111827")
diameter_entry.grid(row=0, column=1, columnspan=2, sticky="ew", pady=5)

calc_button = tk.Button(
    root, text="Calculate", underline=0, command=calculate_pizza, bg="#1D4ED8", fg="#FFFFFF"
)
calc_button.grid(row=1, column=0, sticky="ew", padx=(0, 4), pady=8)

clear_button = tk.Button(
    root, text="Clear", underline=0, command=clear_form, bg="#E5E7EB", fg="#111827"
)
clear_button.grid(row=1, column=1, sticky="ew", padx=4, pady=8)

exit_button = tk.Button(
    root, text="Exit", underline=0, command=exit_app, bg="#E5E7EB", fg="#111827"
)
exit_button.grid(row=1, column=2, sticky="ew", padx=(4, 0), pady=8)

message_label = tk.Label(root, text="", bg="#F3F4F6", fg="#B91C1C", anchor="w")
message_label.grid(row=2, column=0, columnspan=3, sticky="w", pady=(6, 2))

slices_label = tk.Label(root, text="", bg="#F3F4F6", fg="#111827", anchor="w")
slices_label.grid(row=3, column=0, columnspan=3, sticky="w", pady=2)

area_label = tk.Label(root, text="", bg="#F3F4F6", fg="#111827", anchor="w")
area_label.grid(row=4, column=0, columnspan=3, sticky="w", pady=2)

# Tooltips and shortcuts
Hovertip(diameter_entry, "Enter diameter between 6 and 36 inches.")
Hovertip(calc_button, "Calculate slices and area (Enter or Alt+C).")
Hovertip(clear_button, "Clear form (Alt+L).")
Hovertip(exit_button, "Exit program (Alt+X).")

root.bind("<Return>", calculate_pizza)
for key in ("<Alt-c>", "<Alt-C>"):
    root.bind(key, calculate_pizza)
for key in ("<Alt-l>", "<Alt-L>"):
    root.bind(key, clear_form)
for key in ("<Alt-x>", "<Alt-X>"):
    root.bind(key, exit_app)

diameter_entry.focus_set()
root.mainloop()