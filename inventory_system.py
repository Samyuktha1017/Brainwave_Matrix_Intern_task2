import tkinter as tk
from tkinter import messagebox
import json
import os

DATA_FILE = "inventory_data.json"
USER_FILE = "users.json"


# ---------------------- User Authentication ----------------------
def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            return json.load(f)
    return {"admin": "admin123"}  # default admin user


def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f)


def authenticate(username, password):
    users = load_users()
    return users.get(username) == password


# ---------------------- Inventory Management ----------------------
def load_inventory():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}


def save_inventory(inventory):
    with open(DATA_FILE, "w") as f:
        json.dump(inventory, f)


# ---------------------- GUI Application ----------------------
class InventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Inventory Management System")
        self.root.geometry("600x400")
        self.inventory = load_inventory()
        self.login_screen()

    def login_screen(self):
        self.clear_screen()
        tk.Label(self.root, text="Login", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Username").pack()
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack()

        tk.Label(self.root, text="Password").pack()
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack()

        tk.Button(self.root, text="Login", command=self.login).pack(pady=5)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if authenticate(username, password):
            self.main_menu()
        else:
            messagebox.showerror("Error", "Invalid username or password")

    def main_menu(self):
        self.clear_screen()
        tk.Label(self.root, text="Inventory Management System", font=("Arial", 16)).pack(pady=10)

        tk.Button(self.root, text="Add Product", command=self.add_product).pack(pady=5)
        tk.Button(self.root, text="Edit Product", command=self.edit_product).pack(pady=5)
        tk.Button(self.root, text="Delete Product", command=self.delete_product).pack(pady=5)
        tk.Button(self.root, text="View Inventory", command=self.view_inventory).pack(pady=5)
        tk.Button(self.root, text="Generate Reports", command=self.generate_reports).pack(pady=5)

    def add_product(self):
        self.clear_screen()
        tk.Label(self.root, text="Add Product", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Product Name").pack()
        self.product_name = tk.Entry(self.root)
        self.product_name.pack()

        tk.Label(self.root, text="Quantity").pack()
        self.product_quantity = tk.Entry(self.root)
        self.product_quantity.pack()

        tk.Label(self.root, text="Price").pack()
        self.product_price = tk.Entry(self.root)
        self.product_price.pack()

        tk.Button(self.root, text="Save", command=self.save_product).pack(pady=5)
        tk.Button(self.root, text="Back", command=self.main_menu).pack()

    def save_product(self):
        name = self.product_name.get()
        quantity = self.product_quantity.get()
        price = self.product_price.get()

        if not name or not quantity.isdigit() or not price.replace('.', '', 1).isdigit():
            messagebox.showerror("Error", "Invalid input")
            return

        self.inventory[name] = {"quantity": int(quantity), "price": float(price)}
        save_inventory(self.inventory)
        messagebox.showinfo("Success", "Product added successfully!")
        self.main_menu()

    def edit_product(self):
        self.clear_screen()
        tk.Label(self.root, text="Edit Product", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Product Name").pack()
        self.edit_name = tk.Entry(self.root)
        self.edit_name.pack()

        tk.Label(self.root, text="New Quantity").pack()
        self.edit_quantity = tk.Entry(self.root)
        self.edit_quantity.pack()

        tk.Label(self.root, text="New Price").pack()
        self.edit_price = tk.Entry(self.root)
        self.edit_price.pack()

        tk.Button(self.root, text="Update", command=self.update_product).pack(pady=5)
        tk.Button(self.root, text="Back", command=self.main_menu).pack()

    def update_product(self):
        name = self.edit_name.get()
        if name not in self.inventory:
            messagebox.showerror("Error", "Product not found")
            return

        quantity = self.edit_quantity.get()
        price = self.edit_price.get()

        if quantity and not quantity.isdigit():
            messagebox.showerror("Error", "Quantity must be a number")
            return
        if price and not price.replace('.', '', 1).isdigit():
            messagebox.showerror("Error", "Price must be a number")
            return

        if quantity:
            self.inventory[name]["quantity"] = int(quantity)
        if price:
            self.inventory[name]["price"] = float(price)

        save_inventory(self.inventory)
        messagebox.showinfo("Success", "Product updated successfully!")
        self.main_menu()

    def delete_product(self):
        self.clear_screen()
        tk.Label(self.root, text="Delete Product", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Product Name").pack()
        self.delete_name = tk.Entry(self.root)
        self.delete_name.pack()

        tk.Button(self.root, text="Delete", command=self.remove_product).pack(pady=5)
        tk.Button(self.root, text="Back", command=self.main_menu).pack()

    def remove_product(self):
        name = self.delete_name.get()
        if name not in self.inventory:
            messagebox.showerror("Error", "Product not found")
            return

        del self.inventory[name]
        save_inventory(self.inventory)
        messagebox.showinfo("Success", "Product deleted successfully!")
        self.main_menu()

    def view_inventory(self):
        self.clear_screen()
        tk.Label(self.root, text="Inventory", font=("Arial", 16)).pack(pady=10)

        for product, details in self.inventory.items():
            tk.Label(self.root, text=f"{product}: {details['quantity']} units, ${details['price']:.2f}").pack()

        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def generate_reports(self):
        self.clear_screen()
        tk.Label(self.root, text="Reports", font=("Arial", 16)).pack(pady=10)

        low_stock = [p for p, d in self.inventory.items() if d["quantity"] < 5]
        if low_stock:
            tk.Label(self.root, text=f"Low Stock: {', '.join(low_stock)}").pack()
        else:
            tk.Label(self.root, text="No low stock items.").pack()

        total_value = sum(d["quantity"] * d["price"] for d in self.inventory.values())
        tk.Label(self.root, text=f"Total Inventory Value: ${total_value:.2f}").pack()

        tk.Button(self.root, text="Back", command=self.main_menu).pack(pady=5)

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryApp(root)
    root.mainloop()
