import tkinter as tk
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        birth_date = date(year, month, day)
        today = date.today()

        # Calculate age
        age_years = today.year - birth_date.year
        age_months = today.month - birth_date.month
        age_days = today.day - birth_date.day

        # Adjust if birthday hasn't occurred yet this year
        if age_days < 0:
            age_months -= 1
            age_days += (date(today.year, today.month, 1) - date(today.year, today.month - 1, 1)).days
        if age_months < 0:
            age_years -= 1
            age_months += 12

        messagebox.showinfo("Age Result", f"Your Age: {age_years} years, {age_months} months, {age_days} days")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values for day, month, and year.")

# Create main window
root = tk.Tk()
root.title("Age Calculator")
root.geometry("300x250")
root.resizable(False, False)

# Labels and entries
tk.Label(root, text="Enter your Date of Birth", font=("Arial", 12, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=5)

tk.Label(frame, text="Day:").grid(row=0, column=0, padx=5, pady=5)
day_entry = tk.Entry(frame, width=5)
day_entry.grid(row=0, column=1)

tk.Label(frame, text="Month:").grid(row=1, column=0, padx=5, pady=5)
month_entry = tk.Entry(frame, width=5)
month_entry.grid(row=1, column=1)

tk.Label(frame, text="Year:").grid(row=2, column=0, padx=5, pady=5)
year_entry = tk.Entry(frame, width=5)
year_entry.grid(row=2, column=1)

# Button
tk.Button(root, text="Calculate Age", command=calculate_age, bg="lightblue").pack(pady=15)

root.mainloop()
