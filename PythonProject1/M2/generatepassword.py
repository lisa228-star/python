from customtkinter import *
win = CTk()
win.geometry("400x400")
win.title("Password Generator")
win.maxsize(400, 400)
set_default_color_theme("green")
set_appearance_mode("dark")

font = ("verdana", 30, "bold")

password_entry = CTkEntry(win, width=220)
password_entry.grid(row=0, column=0, padx=10, pady=10)

btn_generate = CTkButton(win, text = "Generate")
btn_generate.grid(row=0, column=1, padx=10, pady=10)

settings_fram = CTkFrame(win,width = 200, fg_color = "gray")
settings_fram.grid(row=1, column=0, padx=10, pady=10)

l_chars_btn = CTkCheckBox(settings_fram, text = "Малі літери",width = 200)
l_chars_btn.pack(pady = 10)

up_chars_btn = CTkCheckBox(settings_fram, text = "Великі літери",width = 200)
up_chars_btn.pack(pady = 10)


spcec_chars_btn = CTkCheckBox(settings_fram, text = "Спец символи",width = 200)
spcec_chars_btn.pack(pady = 10)

num_chars_btn = CTkCheckBox(settings_fram, text = "Номери символи",width = 200)
num_chars_btn.pack(pady = 10)

win.mainloop()