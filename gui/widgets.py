from tkinter import Label, Entry, Button, messagebox, Frame

import pyperclip

from services.password_generator import generate_password
from services.storage import save_password, find_password, show_passwords


def create_widgets(window, site, username, password):

    site_label = Label(window, text="Site:", font=("Helvetica", 14, "bold"), bg="#fffec6", fg="#5b5847")
    site_label.grid(row=2, column=0)

    username_label = Label(window, text="Username:", font=("Helvetica", 14, "bold"), bg="#fffec6", fg="#5b5847")
    username_label.grid(row=3, column=0)

    password_label = Label(window, text="Password:", font=("Helvetica", 14, "bold"), bg="#fffec6",fg="#5b5847")
    password_label.grid(row=4, column=0)

    site_entry = Entry(window, width=35, textvariable=site)
    site_entry.grid(row=2, column=1)

    username_entry = Entry(window, width=35, textvariable=username)
    username_entry.grid(row=3, column=1)

    password_entry = Entry(window, width=35, textvariable=password)
    password_entry.grid(row=4, column=1)

    space = Label(window, text=" ", bg="#fffec6")
    space.grid(row=5, column=0)

    button_generate = Button(
        window,
        text="Generate Password",
        font=("Helvetica", 12, "bold"),
        command=lambda: [password.set(generate_password()),
                         pyperclip.copy(password.get())
        ], bg="#96b49c", fg="#5b5847"
    )
    button_generate.grid(row=6, column=1)

    button_add = Button(
        window,
        text="Add Password",
        font=("Helvetica", 12, "bold"),
        command=lambda: save_password(site, username, password, site_entry, username_entry, password_entry),
        bg="#96b49c", fg="#5b5847"
    )
    button_add.grid(row=6, column=3)

    button_search = Button(
        window,
        text="Search Password",
        font=("Helvetica",12, "bold"),
        command=lambda: messagebox.showinfo("Search Result", find_password(site.get())),
        bg="#96b49c", fg="#5b5847"
    )
    button_search.grid(row=6, column=0)

    space = Label(window, text=" ", bg="#fffec6")
    space.grid(row=7, column=0)

    button_show = Button(
        window,
        text="Show Passwords",
        font=("Helvetica", 12, "bold"),
        command=lambda: show_passwords(window),
        bg="#96b49c", fg="#5b5847"
    )
    button_show.grid(row=8, column=1)

