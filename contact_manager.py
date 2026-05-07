import customtkinter as ctk
from tkinter import messagebox
import json
import os

# =========================================
# SETTINGS
# =========================================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# =========================================
# WINDOW
# =========================================
app = ctk.CTk()
app.geometry("1100x700")
app.title("📱 Contact Management System")

# =========================================
# FILE
# =========================================
FILE_NAME = "contacts.json"

# =========================================
# LOAD CONTACTS
# =========================================
def load_contacts():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except:
            return []
    return []

# =========================================
# SAVE CONTACTS
# =========================================
def save_contacts():
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# =========================================
# CONTACTS LIST
# =========================================
contacts = load_contacts()

# =========================================
# SHOW CONTACTS
# =========================================
def show_contacts(filtered_contacts=None):

    contact_box.delete("1.0", "end")

    data = filtered_contacts if filtered_contacts else contacts

    if len(data) == 0:
        contact_box.insert("end", "No contacts available.")
        return

    for index, contact in enumerate(data, start=1):

        contact_box.insert(
            "end",
            f"""
{index}. 👤 {contact['name']}
   📞 {contact['phone']}
   📧 {contact['email']}

----------------------------------------
"""
        )

# =========================================
# CLEAR INPUTS
# =========================================
def clear_inputs():
    name_entry.delete(0, "end")
    phone_entry.delete(0, "end")
    email_entry.delete(0, "end")

# =========================================
# ADD CONTACT
# =========================================
def add_contact():

    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()

    if name == "" or phone == "" or email == "":
        messagebox.showerror(
            "Error",
            "Please fill all fields!"
        )
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    save_contacts()
    show_contacts()
    clear_inputs()

    messagebox.showinfo(
        "Success",
        "Contact added successfully!"
    )

# =========================================
# DELETE CONTACT
# =========================================
def delete_contact():

    number = delete_entry.get().strip()

    if number == "":
        messagebox.showerror(
            "Error",
            "Enter contact number!"
        )
        return

    try:
        number = int(number)

        if number < 1 or number > len(contacts):
            messagebox.showerror(
                "Error",
                "Invalid contact number!"
            )
            return

        deleted_contact = contacts.pop(number - 1)

        save_contacts()
        show_contacts()

        delete_entry.delete(0, "end")

        messagebox.showinfo(
            "Deleted",
            f"{deleted_contact['name']} deleted successfully!"
        )

    except:
        messagebox.showerror(
            "Error",
            "Enter valid number!"
        )

# =========================================
# SEARCH CONTACT
# =========================================
def search_contact():

    keyword = search_entry.get().lower().strip()

    if keyword == "":
        show_contacts()
        return

    filtered = []

    for contact in contacts:

        if (
            keyword in contact["name"].lower()
            or keyword in contact["phone"]
            or keyword in contact["email"].lower()
        ):
            filtered.append(contact)

    show_contacts(filtered)

# =========================================
# LOAD CONTACT FOR UPDATE
# =========================================
def load_contact():

    number = update_entry.get().strip()

    if number == "":
        messagebox.showerror(
            "Error",
            "Enter contact number!"
        )
        return

    try:
        number = int(number)

        if number < 1 or number > len(contacts):
            messagebox.showerror(
                "Error",
                "Invalid contact number!"
            )
            return

        contact = contacts[number - 1]

        clear_inputs()

        name_entry.insert(0, contact["name"])
        phone_entry.insert(0, contact["phone"])
        email_entry.insert(0, contact["email"])

        messagebox.showinfo(
            "Loaded",
            "Contact loaded successfully!\nNow edit details and click UPDATE."
        )

    except:
        messagebox.showerror(
            "Error",
            "Enter valid number!"
        )

# =========================================
# UPDATE CONTACT
# =========================================
def update_contact():

    number = update_entry.get().strip()

    if number == "":
        messagebox.showerror(
            "Error",
            "Enter contact number!"
        )
        return

    try:
        number = int(number)

        if number < 1 or number > len(contacts):
            messagebox.showerror(
                "Error",
                "Invalid contact number!"
            )
            return

        name = name_entry.get().strip()
        phone = phone_entry.get().strip()
        email = email_entry.get().strip()

        if name == "" or phone == "" or email == "":
            messagebox.showerror(
                "Error",
                "Please fill all fields!"
            )
            return

        contacts[number - 1] = {
            "name": name,
            "phone": phone,
            "email": email
        }

        save_contacts()
        show_contacts()
        clear_inputs()

        update_entry.delete(0, "end")

        messagebox.showinfo(
            "Updated",
            "Contact updated successfully!"
        )

    except:
        messagebox.showerror(
            "Error",
            "Enter valid number!"
        )

# =========================================
# TITLE
# =========================================
title = ctk.CTkLabel(
    app,
    text="📱 CONTACT MANAGEMENT SYSTEM",
    font=("Arial", 32, "bold"),
    text_color="cyan"
)

title.pack(pady=20)

# =========================================
# MAIN FRAME
# =========================================
main_frame = ctk.CTkFrame(app)

main_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)

# =========================================
# LEFT FRAME
# =========================================
left_frame = ctk.CTkFrame(main_frame)

left_frame.pack(
    side="left",
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

# =========================================
# RIGHT FRAME
# =========================================
right_frame = ctk.CTkFrame(main_frame)

right_frame.pack(
    side="right",
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

# =========================================
# INPUT TITLE
# =========================================
input_title = ctk.CTkLabel(
    left_frame,
    text="➕ Add / Update Contact",
    font=("Arial", 24, "bold")
)

input_title.pack(pady=15)

# =========================================
# NAME ENTRY
# =========================================
name_entry = ctk.CTkEntry(
    left_frame,
    placeholder_text="Enter Name",
    width=320,
    height=45,
    font=("Arial", 18)
)

name_entry.pack(pady=10)

# =========================================
# PHONE ENTRY
# =========================================
phone_entry = ctk.CTkEntry(
    left_frame,
    placeholder_text="Enter Phone Number",
    width=320,
    height=45,
    font=("Arial", 18)
)

phone_entry.pack(pady=10)

# =========================================
# EMAIL ENTRY
# =========================================
email_entry = ctk.CTkEntry(
    left_frame,
    placeholder_text="Enter Email Address",
    width=320,
    height=45,
    font=("Arial", 18)
)

email_entry.pack(pady=10)

# =========================================
# ADD BUTTON
# =========================================
add_btn = ctk.CTkButton(
    left_frame,
    text="➕ Add Contact",
    command=add_contact,
    width=250,
    height=45,
    font=("Arial", 18, "bold"),
    fg_color="#00BFFF"
)

add_btn.pack(pady=15)

# =========================================
# UPDATE SECTION
# =========================================
update_label = ctk.CTkLabel(
    left_frame,
    text="✏ Update Contact",
    font=("Arial", 22, "bold")
)

update_label.pack(pady=15)

update_entry = ctk.CTkEntry(
    left_frame,
    placeholder_text="Enter Contact Number",
    width=250,
    height=40
)

update_entry.pack(pady=10)

load_btn = ctk.CTkButton(
    left_frame,
    text="📥 Load Contact",
    command=load_contact,
    width=250,
    height=45,
    font=("Arial", 18, "bold"),
    fg_color="orange"
)

load_btn.pack(pady=10)

update_btn = ctk.CTkButton(
    left_frame,
    text="✏ Update Contact",
    command=update_contact,
    width=250,
    height=45,
    font=("Arial", 18, "bold"),
    fg_color="purple"
)

update_btn.pack(pady=10)

# =========================================
# DELETE SECTION
# =========================================
delete_label = ctk.CTkLabel(
    left_frame,
    text="🗑 Delete Contact",
    font=("Arial", 22, "bold")
)

delete_label.pack(pady=15)

delete_entry = ctk.CTkEntry(
    left_frame,
    placeholder_text="Enter Contact Number",
    width=250,
    height=40
)

delete_entry.pack(pady=10)

delete_btn = ctk.CTkButton(
    left_frame,
    text="🗑 Delete Contact",
    command=delete_contact,
    width=250,
    height=45,
    font=("Arial", 18, "bold"),
    fg_color="red"
)

delete_btn.pack(pady=10)

# =========================================
# SEARCH TITLE
# =========================================
search_title = ctk.CTkLabel(
    right_frame,
    text="🔍 Search Contact",
    font=("Arial", 24, "bold")
)

search_title.pack(pady=15)

# =========================================
# SEARCH ENTRY
# =========================================
search_entry = ctk.CTkEntry(
    right_frame,
    placeholder_text="Search Name / Phone / Email",
    width=400,
    height=45,
    font=("Arial", 18)
)

search_entry.pack(pady=10)

# =========================================
# SEARCH BUTTON
# =========================================
search_btn = ctk.CTkButton(
    right_frame,
    text="🔍 Search",
    command=search_contact,
    width=200,
    height=45,
    font=("Arial", 18, "bold"),
    fg_color="green"
)

search_btn.pack(pady=10)

# =========================================
# CONTACT LIST TITLE
# =========================================
list_title = ctk.CTkLabel(
    right_frame,
    text="📋 Contact List",
    font=("Arial", 24, "bold"),
    text_color="gold"
)

list_title.pack(pady=15)

# =========================================
# CONTACT BOX
# =========================================
contact_box = ctk.CTkTextbox(
    right_frame,
    width=500,
    height=400,
    font=("Consolas", 16)
)

contact_box.pack(pady=10)

# =========================================
# FOOTER
# =========================================
footer = ctk.CTkLabel(
    app,
    text="💻 Built with Python + CustomTkinter",
    font=("Arial", 14),
    text_color="gray"
)

footer.pack(side="bottom", pady=10)

# =========================================
# INITIAL DISPLAY
# =========================================
show_contacts()

# =========================================
# RUN APP
# =========================================
app.mainloop()