from tkinter import Tk, StringVar, PhotoImage, Label, ttk, Canvas, Frame
from gui.widgets import create_widgets

def create_main_window():
    window = Tk()
    window.title("Password Manager")
    window.config(padx=20, pady=20, bg="#fffec6")

    title = Label(window, text="Password Manager", font=("Helvetica", 18, "bold"), bg="#fffec6", fg="#5b5847")
    title.grid(row=0, column=1)

    canvas = Canvas(window, width=200, height=200, bg="#fffec6", highlightthickness=0)
    logo_img = PhotoImage(file="assets/lock.png")
    canvas.create_image(100, 100, image=logo_img)
    canvas.grid(row=1, column=1)

    site = StringVar()
    username = StringVar()
    password = StringVar()

    create_widgets(window, site, username, password)

    window.mainloop()