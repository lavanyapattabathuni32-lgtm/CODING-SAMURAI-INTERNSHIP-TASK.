
import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Main frame with black border for the entire canvas
main_frame = tk.Frame(root, borderwidth=5, relief="solid", bg="white")  # Solid black border, white background for contrast
main_frame.pack(fill="both", expand=True, padx=10, pady=10)  # Pack with padding for spacing

# Display entry field (inside the frame)
display = tk.Entry(main_frame, font=("Arial", 24), borderwidth=5, relief="sunken", justify="right")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

# Global variables
current_input = ""  # Current number being typed
operator = ""  # Selected operator (+, -, *, /)
first_number = 0  # First operand
expression = ""  # Full expression for display

def button_click(value):
    global current_input, expression
    current_input += str(value)
    expression += str(value)
    display.delete(0, tk.END)
    display.insert(0, expression)

def clear_display():
    global current_input, operator, first_number, expression
    current_input = ""
    operator = ""
    first_number = 0
    expression = ""
    display.delete(0, tk.END)

def set_operator(op):
    global operator, first_number, current_input, expression
    if current_input:  # Only set if there's input
        first_number = float(current_input)
        operator = op
        expression += f" {op} "  # Append operator with spaces to the expression
        display.delete(0, tk.END)
        display.insert(0, expression)
        current_input = ""  # Reset for next number

def calculate():
    global current_input, operator, first_number, expression
    if current_input and operator:
        second_number = float(current_input)
        if operator == "+":
            result = first_number + second_number
        elif operator == "-":
            result = first_number - second_number
        elif operator == "*":
            result = first_number * second_number
        elif operator == "/":
            if second_number != 0:
                result = first_number / second_number
            else:
                result = "Error"  # Handle division by zero
        display.delete(0, tk.END)
        display.insert(0, str(result))
        expression = str(result)  # Reset expression to result for chaining
        current_input = str(result)
        operator = ""

# Button configurations (increased borderwidth for bolder black borders)
button_font = ("Arial", 18)
button_bg = "#f0f0f0"
button_active_bg = "#d0d0d0"
button_borderwidth = 4  # Increased for bolder borders

# Buttons (placed inside main_frame)
tk.Button(main_frame, text="7", font=button_font, bg=button_bg, activebackground=button_active_bg, borderwidth=button_borderwidth, relief="raised", command=lambda: button_click(7)).grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="8", font=button_font, bg=button_bg, activebackground=button_active_bg, borderwidth=button_borderwidth, relief="raised", command=lambda: button_click(8)).grid(row=1, column=1, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="9", font=button_font, bg=button_bg, activebackground=button_active_bg, borderwidth=button_borderwidth, relief="raised", command=lambda: button_click(9)).grid(row=1, column=2, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="/", font=button_font, bg="#ffa500", activebackground="#ff8c00", borderwidth=button_borderwidth, relief="raised", command=lambda: set_operator("/")).grid(row=1, column=3, sticky="nsew", padx=5, pady=5)

tk.Button(main_frame, text="4", font=button_font, bg=button_bg, activebackground=button_active_bg, borderwidth=button_borderwidth, relief="raised", command=lambda: button_click(4)).grid(row=2, column=0, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="5", font=button_font, bg=button_bg, activebackground=button_active_bg, borderwidth=button_borderwidth, relief="raised", command=lambda: button_click(5)).grid(row=2, column=1, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="6", font=button_font, bg=button_bg, activebackground=button_active_bg, borderwidth=button_borderwidth, relief="raised", command=lambda: button_click(6)).grid(row=2, column=2, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="*", font=button_font, bg="#ffa500", activebackground="#ff8c00", borderwidth=button_borderwidth, relief="raised", command=lambda: set_operator("*")).grid(row=2, column=3, sticky="nsew", padx=5, pady=5)

tk.Button(main_frame, text="1", font=button_font, bg=button_bg, activebackground=button_active_bg, borderwidth=button_borderwidth, relief="raised", command=lambda: button_click(1)).grid(row=3, column=0, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="2", font=button_font, bg=button_bg, activebackground=button_active_bg, borderwidth=button_borderwidth, relief="raised", command=lambda: button_click(2)).grid(row=3, column=1, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="3", font=button_font, bg=button_bg, activebackground=button_active_bg, borderwidth=button_borderwidth, relief="raised", command=lambda: button_click(3)).grid(row=3, column=2, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="-", font=button_font, bg="#ffa500", activebackground="#ff8c00", borderwidth=button_borderwidth, relief="raised", command=lambda: set_operator("-")).grid(row=3, column=3, sticky="nsew", padx=5, pady=5)

tk.Button(main_frame, text="0", font=button_font, bg=button_bg, activebackground=button_active_bg, borderwidth=button_borderwidth, relief="raised", command=lambda: button_click(0)).grid(row=4, column=0, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="C", font=button_font, bg="#ff6347", activebackground="#ff4500", borderwidth=button_borderwidth, relief="raised", command=clear_display).grid(row=4, column=1, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="=", font=button_font, bg="#32cd32", activebackground="#228b22", borderwidth=button_borderwidth, relief="raised", command=calculate).grid(row=4, column=2, sticky="nsew", padx=5, pady=5)
tk.Button(main_frame, text="+", font=button_font, bg="#ffa500", activebackground="#ff8c00", borderwidth=button_borderwidth, relief="raised", command=lambda: set_operator("+")).grid(row=4, column=3, sticky="nsew", padx=5, pady=5)

# Configure grid weights for responsiveness (on main_frame)
for i in range(5):
    main_frame.grid_rowconfigure(i, weight=1)
for j in range(4):
    main_frame.grid_columnconfigure(j, weight=1)

# Start the GUI event loop
root.mainloop()
