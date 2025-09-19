"""Fines page."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import fine
from gui_data import fine_row
import saveload
import variables

class FinesPage(ttk.Frame):
    """Refuel page class."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)
        self.load_page()

    def load_page(self):
        """Load the page."""
        # First row.
        self.label_average = ttk.Label(self, text=fine.Fine.get_fine_cost_per_distance_string())
        self.label_average.grid(column=0, row=0, columnspan=2)

        self.label_total = ttk.Label(self, text=fine.Fine.get_total_fine_cost_string())
        self.label_total.grid(column=2, row=0, columnspan=2)

        # Second row.
        self.label_name = ttk.Label(self, text="Name")
        self.label_name.grid(column=0, row=1)

        self.label_cost = ttk.Label(self, text="Cost")
        self.label_cost.grid(column=1, row=1)

        self.label_notes = ttk.Label(self, text="Notes")
        self.label_notes.grid(column=2, row=1)

        self.button_new_add = ttk.Button(self, text="Add New", command=self.add_fine)
        self.button_new_add.grid(column=3, row=1)

        # Data.
        for i, row_object in enumerate(variables.FINES):
            row_object.create_row(row=i+2, parent=self)

    def add_fine(self):
        """Add a fine."""
        # Move all fines further down.
        for widget in self.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= 2:
                widget.grid(row=grid["row"]+1)

        data = fine.Fine()
        row = fine_row.FineRow(data)
        row.create_row(parent=self)

        variables.FINES.insert(0, row)
        saveload.save_fines()

    def calculate_values(self):
        """Calculate values."""
        self.label_average.configure(text=fine.Fine.get_fine_cost_per_distance_string())
        self.label_total.configure(text=fine.Fine.get_total_fine_cost_string())
