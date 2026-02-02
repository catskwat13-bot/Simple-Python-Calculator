import ast
import math
import operator
import tkinter as tk
from tkinter import messagebox

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

FUNCTIONS = {
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "sqrt": math.sqrt,
    "log": math.log10,
    "ln": math.log,
    "abs": abs,
}

CONSTANTS = {
    "pi": math.pi,
    "e": math.e,
}


def safe_eval(expression):
    tree = ast.parse(expression, mode="eval")
    return _eval_node(tree.body)


def _eval_node(node):
    if isinstance(node, ast.BinOp):
        operator_func = OPERATORS.get(type(node.op))
        if not operator_func:
            raise ValueError("Unsupported operator.")
        return operator_func(_eval_node(node.left), _eval_node(node.right))
    if isinstance(node, ast.UnaryOp):
        operator_func = OPERATORS.get(type(node.op))
        if not operator_func:
            raise ValueError("Unsupported operator.")
        return operator_func(_eval_node(node.operand))
    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name):
            raise ValueError("Unsupported function.")
        func = FUNCTIONS.get(node.func.id)
        if not func:
            raise ValueError("Unknown function.")
        args = [_eval_node(arg) for arg in node.args]
        return func(*args)
    if isinstance(node, ast.Name):
        if node.id in CONSTANTS:
            return CONSTANTS[node.id]
        raise ValueError("Unknown identifier.")
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    raise ValueError("Invalid expression.")


def calculate():
    try:
        expression = entry.get().strip()
        if not expression:
            return
        expression = expression.replace("x", "*").replace("÷", "/")
        result = safe_eval(expression)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except ZeroDivisionError:
        messagebox.showerror("Error", "Division by zero is not allowed.")
    except Exception:
        messagebox.showerror("Error", "Invalid input. Please enter a valid expression.")


def append_to_entry(value):
    entry.insert(tk.END, value)


def clear_entry():
    entry.delete(0, tk.END)


def backspace_entry():
    current = entry.get()
    if current:
        entry.delete(len(current) - 1, tk.END)


def apply_function(func_name):
    current = entry.get().strip()
    if current:
        entry.delete(0, tk.END)
        entry.insert(tk.END, f"{func_name}({current})")
    else:
        entry.insert(tk.END, f"{func_name}(")


root = tk.Tk()
root.title("Advanced Calculator")
root.resizable(False, False)

entry = tk.Entry(root, width=24, font=("Arial", 18), borderwidth=2, relief="solid", justify="right")
entry.grid(row=0, column=0, columnspan=5, padx=6, pady=6)

buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("÷", 1, 3), ("C", 1, 4),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("x", 2, 3), ("⌫", 2, 4),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3), ("(", 3, 4),
    ("0", 4, 0), (".", 4, 1), ("+", 4, 2), ("=", 4, 3), (")", 4, 4),
    ("%", 5, 0), ("**", 5, 1), ("pi", 5, 2), ("e", 5, 3), ("abs", 5, 4),
    ("sqrt", 6, 0), ("sin", 6, 1), ("cos", 6, 2), ("tan", 6, 3), ("log", 6, 4),
    ("ln", 7, 0),
]

for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 12), command=calculate)
    elif text == "C":
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 12), command=clear_entry)
    elif text == "⌫":
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 12), command=backspace_entry)
    elif text in FUNCTIONS:
        btn = tk.Button(
            root,
            text=text,
            width=5,
            height=2,
            font=("Arial", 12),
            command=lambda t=text: apply_function(t),
        )
    else:
        btn = tk.Button(
            root,
            text=text,
            width=5,
            height=2,
            font=("Arial", 12),
            command=lambda t=text: append_to_entry(t),
        )
    btn.grid(row=row, column=col, padx=2, pady=2)

root.mainloop()
