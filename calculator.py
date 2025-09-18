import tkinter as tk

# Function to handle button clicks
def click_button(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + value)

def clear_entry():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Main window
root = tk.Tk()
root.title("Calcify")
root.geometry("350x500")
root.config(bg="#070606")  # Light background

# Entry box
entry = tk.Entry(root, width=15, font=('Arial', 28), borderwidth=8,
                 relief="sunken", justify="right", bg="#fff5f7", fg="#333333")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20, ipady=10)

# Button style function
def create_button(text, row, col, bg_color, fg_color="#333333", cmd=None, colspan=1):
    btn = tk.Button(root, text=text, width=5, height=2, font=('Arial', 18, 'bold'),
                    bg=bg_color, fg=fg_color, activebackground="#e0e0e0",
                    relief="raised", bd=3,
                    command=cmd if cmd else (lambda t=text: click_button(t)))
    btn.grid(row=row, column=col, columnspan=colspan, padx=5, pady=5, sticky="nsew")

# Number buttons (pastel green)
for num, (r, c) in zip("789456123", [(1,0),(1,1),(1,2),(2,0),(2,1),(2,2),(3,0),(3,1),(3,2)]):
    create_button(num, r, c, "#b9fbc0")  # Pastel green

# Zero button (wider)
create_button("0", 4, 0, "#b9fbc0", colspan=2)

# Decimal button
create_button(".", 4, 2, "#b9fbc0")

# Operator buttons (pastel peach)
create_button("+", 1, 3, "#ffd6a5")
create_button("-", 2, 3, "#ffd6a5")
create_button("*", 3, 3, "#ffd6a5")
create_button("/", 4, 3, "#ffd6a5")

# Equal button (pastel blue)
create_button("=", 5, 2, "#a0c4ff", cmd=calculate, colspan=2)

# Clear button (pastel pink)
create_button("C", 5, 0, "#ffadad", cmd=clear_entry, colspan=2)

# Make grid expandable
for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()
