"""Refuel page."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import refuel
from gui_data import refuel_row
import saveload
import variables

class RefuelPage(ttk.Frame):
    """Refuel page class."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)
        self.load_page()

    def load_page(self):
        """Load the page."""
        # First row.
        self.label_average = ttk.Label(self, text="Average")
        self.label_average.grid(column=0, row=0)

        self.label_avg_price = ttk.Label(self, text=refuel.RefuelEvent.get_average_price_string())
        self.label_avg_price.grid(column=1, row=0, columnspan=3)

        self.button_new_add = ttk.Button(self, text="Add New", command=self.add_refuel_event)
        self.button_new_add.grid(column=4, row=0)

        # Second row.
        self.label_country = ttk.Label(self, text="Country")
        self.label_country.grid(column=0, row=1)

        self.label_litres = ttk.Label(self, text="Litres")
        self.label_litres.grid(column=1, row=1)

        self.label_price = ttk.Label(self, text="Price")
        self.label_price.grid(column=2, row=1)

        self.label_notes = ttk.Label(self, text="Notes")
        self.label_notes.grid(column=3, row=1)

        # Data.
        for i, row_object in enumerate(variables.REFUELS):
            row_object.create_row(row=i+2, parent=self)

    def add_refuel_event(self):
        """Add a refuel event."""
        # Make room for the new row.
        for widget in self.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= 2:
                widget.grid(row=grid["row"]+1)

        # Add the object.
        data = refuel.RefuelEvent()
        row = refuel_row.RefuelRow(data)
        row.create_row(parent=self)

        variables.REFUELS.insert(0, row)
        saveload.save_refuels()
