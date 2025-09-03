import json
from tkinter import messagebox, END, LEFT, BOTH, RIGHT, Text, Y, Scrollbar, Toplevel


def save_password(site, username, password, site_entry, username_entry, password_entry):
    if len(password.get()) == 0 or len(site.get()) == 0 or len(username.get()) == 0:
        messagebox.showinfo("Oops", "Please fill all fields")
    else:
        new_data = {
            site.get(): {
                "username": username.get(),
                "password": password.get()
            }
        }

        is_ok = messagebox.askokcancel("Save", f"Do you want to save this details? {username.get()}, {password.get()}")
        if is_ok:
            try:
                with open("password.json", "r") as data_file:
                    data = json.load(data_file)
            except FileNotFoundError:
                with open("password.json", "w") as data_file:
                    json.dump(new_data, data_file, indent=4)
            else:
                data.update(new_data)
                with open("password.json", "w") as data_file:
                    json.dump(data, data_file, indent=4)
            finally:
                site_entry.delete(0, END)
                username_entry.delete(0, END)
                password_entry.delete(0, END)


def find_password(site_name):
    try:
        with open("password.json", "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo("Oops", "File not found")
    else:
        site_name_lower = site_name.lower()
        for site, credentials in data.items():
            if site.lower() == site_name_lower:
                return f"Site: {site}\nUser: {credentials['username']}\nPassword: {credentials['password']}"

        return "No details for this site."


def show_passwords(window):
    try:
        with open("password.json", "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        data = {}

    top = Toplevel(window)
    top.title("Saved Passwords")
    top.minsize(400, 300)

    scrollbar = Scrollbar(top)
    scrollbar.pack(side=RIGHT, fill=Y)

    text_area = Text(top, wrap="word", yscrollcommand=scrollbar.set)
    text_area.pack(side=LEFT, fill=BOTH, expand=True)

    if not data:
        text_area.insert(END, "No passwords saved yet.")
    else:
        for site, credentials in data.items():
            text_area.insert(END, f"{site} | {credentials['username']} | {credentials['password']}\n")

    scrollbar.config(command=text_area.yview)