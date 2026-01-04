from customtkinter import *

window = CTk()
window.geometry("300x700")
window.title("My Window")
window.configure(fg_color = "black")

text=CTkLabel(window,text="Hiiii ")
text.pack(pady=50)

btn = CTkButton(window)
btn.pack()
bnt2 = CTkButton(window, text="Click Me")
bnt2.pack()


window.mainloop()

