import tkinter as tk
from tkinter import messagebox,ttk

class RestaurantManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management App")

        self.menu_items = {
            "Burger" : 4,
            "Fries" : 2,
            "Pizza" : 4,
            " Cheese Burger" : 2.5,
            "Drinks" : 1
        }
        self.exchange_rate = 1515
        self.setup_background(root)
        self.ttk.Frame(root)
        Frame.place(relx=0.5,rely=0.5,anchor=tk.CENTER)
        ttk.Label(frame,text="Restuarant Order Management",font=("Times new roman",20,"bold")).grid(row=0,columnspan=3,padx=10 ,pady=10)
        self.menu_labels = {}
        self.menu_quantities = {}

        for i,(item,price) in enumerate(self.menu_items.items(),start=1):
            self.menu_labels[item] = ttk.Label(frame,text=f"{item} (${price})",font=("Times new roman",15))
            labels.grid(row=i, column=0, padx=10, pady=5)
            self.menu_labels[item] = labels

            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_entry

        self.currency_var = tk.StringVar()
        ttk.Label(frame, text="Currency:", 
                  font=("Arial",12)).grid(row=len(self.menu_items)+1, column=0, padx=10, pady=5)
        currency_combo = ttk.Combobox(frame, textvariable=self.currency_var, state="readonly", width=18,
                                      values=["USD", "NRN"])
       currency_dropdown.grid(row=len(self.menu_items)+1, column=1, padx=10, pady=5) 
    self.currency_var.trace("w", self.update_menu-prices)
    order_button = ttk.Button(frame, text="Place Order", command=self.place_order)
    order_button.grid(row=len(self.menu_items)+2, columnspan=3, padx=10, pady=10)
    def setup_background(self, root):
        canvas = tk.
        