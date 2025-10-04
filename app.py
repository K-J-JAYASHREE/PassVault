import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector

# 🔌 Connect to MySQL
def create_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",       # replace
        password="shajini",   # replace
        database="password_manager"
    )

# ➕ Add password
def add_password():
    site = website_entry.get()
    user = username_entry.get()
    pwd = password_entry.get()

    if not site or not user or not pwd:
        messagebox.showwarning("Input Error", "All fields are required.")
        return

    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO passwords (website, username, password) VALUES (%s, %s, %s)", (site, user, pwd))
    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Password saved.")
    clear_entries()

# 🔍 Search password by website
def search_password():
    site = website_entry.get()
    if not site:
        messagebox.showwarning("Input Error", "Enter website to search.")
        return

    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM passwords WHERE website = %s", (site,))
    rows = cursor.fetchall()
    conn.close()

    update_tree(rows)

# 📋 Show all saved passwords
def show_all():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM passwords")
    rows = cursor.fetchall()
    conn.close()

    update_tree(rows)

# 🧹 Clear input fields
def clear_entries():
    website_entry.delete(0, tk.END)
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

# 🪵 Update table
def update_tree(data):
    for row in tree.get_children():
        tree.delete(row)
    for row in data:
        tree.insert("", tk.END, values=row)

# 🖼️ GUI setup
root = tk.Tk()
root.title("Password Manager")
root.geometry("600x400")

# Labels and entries
tk.Label(root, text="Website:").grid(row=0, column=0, padx=10, pady=5)
website_entry = tk.Entry(root, width=30)
website_entry.grid(row=0, column=1)

tk.Label(root, text="Username:").grid(row=1, column=0, padx=10, pady=5)
username_entry = tk.Entry(root, width=30)
username_entry.grid(row=1, column=1)

tk.Label(root, text="Password:").grid(row=2, column=0, padx=10, pady=5)
password_entry = tk.Entry(root, width=30, show="*")
password_entry.grid(row=2, column=1)

# Buttons
tk.Button(root, text="Add Password", command=add_password).grid(row=3, column=0, pady=10)
tk.Button(root, text="Search", command=search_password).grid(row=3, column=1)
tk.Button(root, text="Show All", command=show_all).grid(row=3, column=2)

# Results Table
tree = ttk.Treeview(root, columns=("ID", "Website", "Username", "Password"), show='headings')
tree.heading("ID", text="ID")
tree.heading("Website", text="Website")
tree.heading("Username", text="Username")
tree.heading("Password", text="Password")
tree.column("ID", width=40)
tree.grid(row=4, column=0, columnspan=3, padx=10, pady=10)

root.mainloop()
