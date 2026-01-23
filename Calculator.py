import tkinter as tk
from tkinter import messagebox

# Function to evaluate the expression
def calculate():
    try:
        expression = entry.get()
        # Evaluate the mathematical expression safely
        if 'x' in expression:
            expression = expression.replace('x','*')
        if '÷' in expression:
            expression = expression.replace('÷','/')
        
            
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except ZeroDivisionError:
        messagebox.showerror("Error", "Division by zero is not allowed.")
    except Exception:
        messagebox.showerror("Error", "Invalid input. Please enter a valid expression.")

# Function to append text to the entry field
def append_to_entry(value):
    entry.insert(tk.END, value)

# Function to clear the entry field
def clear_entry():
    entry.delete(0, tk.END)

# Create the main window
root = tk.Tk()
root.title("Simple Calculator")
root.resizable(False, False)

# Entry widget for input/output
entry = tk.Entry(root, width=20, font=("Arial", 18), borderwidth=2, relief="solid", justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=5, pady=5)

# Button layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('÷', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('x', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
    ('%', 5, 0), ('<', 5, 1), ('>', 5, 2), ('**', 5, 3)
]

# Create buttons dynamically
for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 14),
                        command=calculate)
    else:
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 14),
                        command=lambda t=text: append_to_entry(t))
    btn.grid(row=row, column=col, padx=2, pady=2)

# Clear button
clear_btn = tk.Button(root, text="C", width=22, height=2, font=("Arial", 14), command=clear_entry)
clear_btn.grid(row=6, column=1, columnspan=4, padx=2, pady=2)

# Run the application
root.mainloop()
