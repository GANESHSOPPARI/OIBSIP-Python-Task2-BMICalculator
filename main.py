import tkinter as tk
from tkinter import messagebox, ttk

from bmi_calculator import calculate_bmi, classify_bmi
from database import create_database, get_user_records, save_record
from graph import show_bmi_graph

# Create main application window
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("550x550")
root.resizable(False, False)
try:
    create_database()

except RuntimeError as error:
    messagebox.showerror("Database Error", str(error))
    root.destroy()
    raise SystemExit

title = tk.Label(root, text="BMI CALCULATOR", font=("Arial", 22, "bold"))
title.pack(pady=20)


# Username
tk.Label(root, text="Username").pack()
username_entry = tk.Entry(root, width=30)
username_entry.pack(pady=5)


# Weight
tk.Label(root, text="Weight (kg)").pack()
weight_entry = tk.Entry(root, width=30)
weight_entry.pack(pady=5)


# Height
tk.Label(root, text="Height (meters)").pack()
height_entry = tk.Entry(root, width=30)
height_entry.pack(pady=5)


# Result label
result_label = tk.Label(root, text="Enter your details", font=("Arial", 14, "bold"))
result_label.pack(pady=20)


def calculate():
    username = username_entry.get().strip()
    try:
        if not username:
            raise ValueError("Please enter a username.")
        weight_text = weight_entry.get().strip()
        height_text = height_entry.get().strip()
        weight = float(weight_text)
        height = float(height_text)
        bmi = calculate_bmi(weight, height)
        category = classify_bmi(bmi)

        colors = {
            "Underweight": "orange",
            "Normal": "green",
            "Overweight": "orange",
            "Obese": "red",
        }

        result_label.config(
            text=f"BMI: {bmi}\nCategory: {category}", fg=colors[category]
        )
        save_record(username, weight, height, bmi, category)
        messagebox.showinfo("Success", "BMI record saved successfully!")

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))

    except RuntimeError as error:
        messagebox.showerror("Database Error", str(error))


def view_history():
    username = username_entry.get().strip()
    if not username:
        messagebox.showerror("Error", "Enter username first.")
        return

    try:
        records = get_user_records(username)
        if not records:
            messagebox.showinfo("History", "No BMI records found.")
            return
        show_bmi_graph(username, records)

    except (RuntimeError, ValueError) as error:
        messagebox.showerror("Error", str(error))


# Calculate button
calculate_button = ttk.Button(root, text="Calculate BMI", command=calculate)
calculate_button.pack(pady=10)


# History button
history_button = ttk.Button(root, text="View BMI History", command=view_history)
history_button.pack(pady=10)


# Exit button
exit_button = ttk.Button(root, text="Exit", command=root.destroy)
exit_button.pack(pady=10)


# Run application
root.mainloop()
