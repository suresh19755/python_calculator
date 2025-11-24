import tkinter as tk
from tkinter import messagebox
import math

# --- Functions (Same as before) ---
def click_button(item):
    current_text = screen.get()
    screen.delete(0, tk.END)
    screen.insert(0, current_text + str(item))

def clear_screen():
    screen.delete(0, tk.END)

def calculate():
    try:
        expression = screen.get()
        expression = expression.replace('^', '**') 
        result = eval(expression)
        screen.delete(0, tk.END)
        screen.insert(0, str(result))
    except ZeroDivisionError:
        screen.delete(0, tk.END)
        screen.insert(0, "Error: Div by 0")
    except Exception:
        screen.delete(0, tk.END)
        screen.insert(0, "Error")

def calculate_sqrt():
    try:
        current_val = float(screen.get())
        if current_val < 0:
            screen.delete(0, tk.END)
            screen.insert(0, "Error")
        else:
            result = math.sqrt(current_val)
            screen.delete(0, tk.END)
            screen.insert(0, str(round(result, 4)))
    except ValueError:
        screen.delete(0, tk.END)
        screen.insert(0, "Error")

def exit_app():
    root.destroy()

# --- GUI Setup ---

root = tk.Tk()
root.title("CALCI...")

# --- FIX: Increased size to 300x380 to fit Windows buttons ---
root.geometry("300x380") 
root.resizable(False, False)

# --- FIX: Increased entry width to fill the new window size ---
screen = tk.Entry(root, width=22, font=('Arial', 18), borderwidth=5, relief="sunken", justify="right")
screen.grid(row=0, column=0, columnspan=4, padx=10, pady=15)

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
    ('^', 5, 0), ('√', 5, 1), ('=', 5, 2), ('Exit', 5, 3)
]

# Loop to create buttons
for (text, row, col) in buttons:
    # Kept button size small, but window is now larger to accommodate them
    w = 5  # Slight increase to make text clearer
    h = 1
    f = ('Arial', 11)
    
    if text == '=':
        btn = tk.Button(root, text=text, width=w, height=h, font=('Arial', 11, 'bold'), bg="#4CAF50", fg="white", command=calculate)
    elif text == 'C':
        btn = tk.Button(root, text=text, width=w, height=h, font=('Arial', 11, 'bold'), bg="#f44336", fg="white", command=clear_screen)
    elif text == 'Exit':
        btn = tk.Button(root, text=text, width=w, height=h, font=f, bg="gray", fg="white", command=exit_app)
    elif text == '√':
        btn = tk.Button(root, text=text, width=w, height=h, font=f, command=calculate_sqrt)
    elif text == '^':
        btn = tk.Button(root, text=text, width=w, height=h, font=f, command=lambda: click_button('^'))
    else:
        btn = tk.Button(root, text=text, width=w, height=h, font=f, command=lambda t=text: click_button(t))
    
    # Increased padding slightly for cleaner look
    btn.grid(row=row, column=col, padx=5, pady=5)

root.mainloop()