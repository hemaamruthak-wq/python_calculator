import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Variable to store expression
expression = ""
input_text = tk.StringVar()

# Functions
def press(num):
    global expression
    expression = expression + str(num)
    input_text.set(expression)

def clear():
    global expression
    expression = ""
    input_text.set("")

def calculate():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except:
        input_text.set("Error")
        expression = ""

# Entry box
entry = tk.Entry(
    root,
    textvariable=input_text,
    font=("Arial", 20),
    bd=10,
    relief=tk.RIDGE,
    justify="right"
)
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# Frame for buttons
btn_frame = tk.Frame(root)
btn_frame.pack()

# Buttons layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

# Create buttons
for (text, row, col) in buttons:
    if text == '=':
        button = tk.Button(
            btn_frame, text=text, width=5, height=2,
            font=("Arial", 14), command=calculate
        )
    else:
        button = tk.Button(
            btn_frame, text=text, width=5, height=2,
            font=("Arial", 14),
            command=lambda t=text: press(t)
        )
    button.grid(row=row, column=col, padx=5, pady=5)

# Clear button
clear_button = tk.Button(
    root, text="Clear", font=("Arial", 14),
    command=clear
)
clear_button.pack(pady=10)

# Run app
root.mainloop()