import tkinter as tk

class Calculator:
    def __init__(self, master):
        self.master = master
        self.master.title("Calculator")
        self.master.geometry("400x600")
        self.master.configure(bg="#ffffff")

        self.expression = ""
        self.input_text = tk.StringVar()

        # Create the display
        self.display_frame = tk.Frame(self.master, bg="#ffffff")
        self.display_frame.pack(expand=True, fill='both')

        self.display = tk.Entry(self.display_frame, textvariable=self.input_text, font=('Arial', 24), bd=0, justify='right')
        self.display.pack(expand=True, fill='both', ipadx=8)

        # Create buttons
        self.button_frame = tk.Frame(self.master)
        self.button_frame.pack(expand=True, fill='both')

        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]

        row_val = 0
        col_val = 0

        for button in buttons:
            self.create_button(button, row_val, col_val)
            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1

    def create_button(self, text, row, col):
        button = tk.Button(self.button_frame, text=text, font=('Arial', 18), bg="#f0f0f0", command=lambda: self.on_button_click(text))
        button.grid(row=row, column=col, sticky="nsew", ipadx=10, ipady=10)
        self.button_frame.grid_rowconfigure(row, weight=1)
        self.button_frame.grid_columnconfigure(col, weight=1)

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.input_text.set("")
        elif char == '=':
            try:
                self.expression = str(eval(self.expression))
                self.input_text.set(self.expression)
            except Exception as e:
                self.input_text.set("Error")
                self.expression = ""
        else:
            self.expression += str(char)
            self.input_text.set(self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()