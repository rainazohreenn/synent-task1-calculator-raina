import customtkinter as ctk

# ---------------- Appearance ---------------- #
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Modern Calculator")
app.geometry("380x580")
app.resizable(False, False)

expression = ""

# ---------------- Display ---------------- #
display = ctk.CTkEntry(
    app,
    width=340,
    height=70,
    font=("Arial", 30, "bold"),
    justify="right",
    corner_radius=15
)
display.pack(pady=20)


# ---------------- Functions ---------------- #
def update_display():
    display.delete(0, "end")
    display.insert(0, expression)


def press(value):
    global expression
    expression += str(value)
    update_display()


def clear():
    global expression
    expression = ""
    update_display()


def backspace():
    global expression
    expression = expression[:-1]
    update_display()


def calculate():
    global expression

    try:
        result = eval(expression)

        # Remove .0 for whole numbers
        if isinstance(result, float) and result.is_integer():
            result = int(result)

        expression = str(result)
        update_display()

    except Exception:
        expression = ""
        display.delete(0, "end")
        display.insert(0, "Error")


# ---------------- Keyboard Support ---------------- #
def key_press(event):
    key = event.keysym

    if key in ['0','1','2','3','4','5','6','7','8','9']:
        press(key)

    elif key in ['plus','KP_Add']:
        press('+')

    elif key in ['minus','KP_Subtract']:
        press('-')

    elif key in ['asterisk','KP_Multiply']:
        press('*')

    elif key in ['slash','KP_Divide']:
        press('/')

    elif key == 'period':
        press('.')

    elif key == 'Return':
        calculate()

    elif key == 'BackSpace':
        backspace()

    elif key == 'Escape':
        clear()


app.bind("<Key>", key_press)

# ---------------- Buttons ---------------- #
frame = ctk.CTkFrame(app, fg_color="transparent")
frame.pack()

buttons = [
    ["C", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]

for r, row in enumerate(buttons):
    for c, text in enumerate(row):

        if text == "C":
            command = clear
            color = "#EF4444"
            hover = "#DC2626"

        elif text == "⌫":
            command = backspace
            color = "#3B82F6"
            hover = "#2563EB"

        elif text == "=":
            command = calculate
            color = "#10B981"
            hover = "#059669"

        elif text in ["+", "-", "*", "/", "%"]:
            command = lambda t=text: press(t)
            color = "#10B981"
            hover = "#059669"

        else:
            command = lambda t=text: press(t)
            color = "#2D2D2D"
            hover = "#404040"

        btn = ctk.CTkButton(
            frame,
            text=text,
            command=command,
            width=78,
            height=70,
            corner_radius=15,
            font=("Arial", 22, "bold"),
            fg_color=color,
            hover_color=hover
        )

        btn.grid(row=r, column=c, padx=6, pady=6)

# ---------------- Footer ---------------- #
footer = ctk.CTkLabel(
    app,
    text="Modern Calculator • Built with Python & CustomTkinter",
    font=("Arial", 12)
)
footer.pack(pady=15)

app.mainloop()