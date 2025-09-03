from tkinter import messagebox, END, LEFT, BOTH, RIGHT, Text, Y, Scrollbar, Toplevel


def save_password(site, username, password, site_entry, username_entry, password_entry):
    if len(password.get()) == 0 or len(site.get()) == 0 or len(username.get()) == 0:
        messagebox.showinfo("Oops", "Please fill all fields")
    else:
        is_ok = messagebox.askokcancel("Save", f"Do you want to save this details? {username.get()}, {password.get()}")
        if is_ok:
            with open("password.txt", "a") as data_file:
                data_file.write(f"{site.get()} | {username.get()} | {password.get()}\n")
                site_entry.delete(0, END)
                username_entry.delete(0, END)
                password_entry.delete(0, END)

def find_password(site_name):
    try:
        with open("password.txt", "r") as data_file:
            for line in data_file:
                saved_site, saved_user, saved_pass = line.strip().split(" | ")
                if saved_site == site_name:
                    return f"User: {saved_user}\nPassword: {saved_pass}"
    except FileNotFoundError:
        return "No data file found."
    return "No details for this site."

def show_passwords(window):
    try:
        with open("password.txt", "r") as data_file:
            data = data_file.readlines()
    except FileNotFoundError:
        data = ["No passwords saved yet."]

    top = Toplevel(window)
    top.title("Saved Passwords")
    top.minsize(400, 300)

    scrollbar = Scrollbar(top)
    scrollbar.pack(side=RIGHT, fill=Y)

    text_area = Text(top, wrap="word", yscrollcommand=scrollbar.set)
    text_area.pack(side=LEFT, fill=BOTH, expand=True)

    for line in data:
        text_area.insert(END, line)

    scrollbar.config(command=text_area.yview)