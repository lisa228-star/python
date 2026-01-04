from customtkinter import *

score = 0
def click():
    global score
    score = score + 1
    text.configure(text="Score: " + str(score))




win = CTk()
win.geometry("400 400")
win.title("Clicker")

font = ("verdana", 30, "bold")
text = CTkLabel(win, text="Clicker", font=font)
text.place(x=0, y=0)
text.pack(pady=10)

button = CTkButton(win, text="Click Me", width = 100, height = 100, font=font, command=click)
button.grid(row=0, column=1)
buttonUPG = CTkButton(win, text="UPG", width = 100, height = 100, font=font, command=click)
buttonUPG.grid(row=1, column=1)


button.pack()






win.mainloop()