from tkinter import Tk, Entry, Button, StringVar

class Calculator:
    def __init__(self, master):
        master.title("Calculator")
        master.geometry('357x420+0+0')
        master.config(bg='#1a1a2e') 
        master.resizable(False, False)

        self.equation = StringVar()
        self.entry_value = ''
        Entry(width=17, bg="#16213e", fg="white", font=('Arial Bold', 28),
              bd=0, justify='right', textvariable=self.equation).place(x=0, y=0)
        num_bg = "#3b3b4f"
        op_bg = "#ff9f43"
        eq_bg = "#00b894"
        clr_bg = "#d63031"

        Button(master, width=11, height=4, text='7', relief='flat', bg=num_bg, fg='white', command=lambda: self.show(7)).place(x=0, y=100)
        Button(master, width=11, height=4, text='8', relief='flat', bg=num_bg, fg='white', command=lambda: self.show(8)).place(x=90, y=100)
        Button(master, width=11, height=4, text='9', relief='flat', bg=num_bg, fg='white', command=lambda: self.show(9)).place(x=180, y=100)
        Button(master, width=11, height=4, text='/', relief='flat', bg=op_bg, fg='black', command=lambda: self.show('/')).place(x=270, y=100)

        Button(master, width=11, height=4, text='4', relief='flat', bg=num_bg, fg='white', command=lambda: self.show(4)).place(x=0, y=160)
        Button(master, width=11, height=4, text='5', relief='flat', bg=num_bg, fg='white', command=lambda: self.show(5)).place(x=90, y=160)
        Button(master, width=11, height=4, text='6', relief='flat', bg=num_bg, fg='white', command=lambda: self.show(6)).place(x=180, y=160)
        Button(master, width=11, height=4, text='*', relief='flat', bg=op_bg, fg='black', command=lambda: self.show('*')).place(x=270, y=160)

        Button(master, width=11, height=4, text='1', relief='flat', bg=num_bg, fg='white', command=lambda: self.show(1)).place(x=0, y=220)
        Button(master, width=11, height=4, text='2', relief='flat', bg=num_bg, fg='white', command=lambda: self.show(2)).place(x=90, y=220)
        Button(master, width=11, height=4, text='3', relief='flat', bg=num_bg, fg='white', command=lambda: self.show(3)).place(x=180, y=220)
        Button(master, width=11, height=4, text='-', relief='flat', bg=op_bg, fg='black', command=lambda: self.show('-')).place(x=270, y=220)

        Button(master, width=11, height=4, text='0', relief='flat', bg=num_bg, fg='white', command=lambda: self.show(0)).place(x=0, y=280)
        Button(master, width=11, height=4, text='.', relief='flat', bg=num_bg, fg='white', command=lambda: self.show('.')).place(x=90, y=280)
        Button(master, width=11, height=4, text='+', relief='flat', bg=op_bg, fg='black', command=lambda: self.show('+')).place(x=180, y=280)
        Button(master, width=11, height=4, text='=', relief='flat', bg=eq_bg, fg='white', command=self.solve).place(x=270, y=280)

        Button(master, width=47, height=2, text='C', relief='flat', bg=clr_bg, fg='white', command=self.clear).place(x=0, y=340)

    def show(self, value):
        self.entry_value += str(value)
        self.equation.set(self.entry_value)

    def clear(self):
        self.entry_value = ''
        self.equation.set(self.entry_value)

    def solve(self):
        try:
            result = eval(self.entry_value)
            self.equation.set(result)
            self.entry_value = str(result)
        except:
            self.equation.set("Error")
            self.entry_value = ''

root = Tk()
calculator = Calculator(root)
root.mainloop()
