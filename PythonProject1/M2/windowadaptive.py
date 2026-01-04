from customtkinter import *

class MainWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry("400x400")

        self.btn = CTkButton(self, text="Click me", width=50, height=50)
        self.btn.place(x=0, y=0)

    def btn_adaptive(self):
        self.btn.place(x=self.winfo.width-self.btn.winfo_width(), y=self.btn.winfo_height-self.btn.winfo_height())
        self.after(100, self.btn.adaptive)


MainWindow().mainloop()
