"""Toll road class."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import toll
from gui_data import toll_row
import saveload
import variables


class TollsPage(ttk.Frame):
    """Tolls page class."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)
        for row in variables.TOLLS:
            row.frame = self

        self.load_page()

    def load_page(self):
        """Load the page."""
        self.label_start = ttk.Label(self, text="Start")
        self.label_start.grid(column=1, row=0, columnspan=2)

        self.label_end = ttk.Label(self, text="End")
        self.label_end.grid(column=3, row=0, columnspan=2)

        self.button_add = ttk.Button(self, text="Add New", command=self.add_toll)
        self.button_add.grid(column=5, row=0, columnspan=2)

        self.label_country = ttk.Label(self, text="Country")
        self.label_country.grid(column=0, row=1)

        self.label_start_road = ttk.Label(self, text="Road")
        self.label_start_road.grid(column=1, row=1)

        self.label_start_location = ttk.Label(self, text="Location")
        self.label_start_location.grid(column=2, row=1)

        self.label_end_road = ttk.Label(self, text="Road")
        self.label_end_road.grid(column=3, row=1)

        self.label_end_location = ttk.Label(self, text="Location")
        self.label_end_location.grid(column=4, row=1)

        self.label_price = ttk.Label(self, text="Price")
        self.label_price.grid(column=5, row=1)

        self.label_notes = ttk.Label(self, text="Notes")
        self.label_notes.grid(column=6, row=1)

        # Data.
        for i, row_object in enumerate(variables.TOLLS):
            row_object.create_row(row=i+2, parent=self)

    def add_toll(self):
        """Add a new toll."""
        # Make room for the new row.
        for widget in self.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= 2:
                widget.grid(row=grid["row"]+1)

        # Add the object.
        data = toll.Toll()
        row = toll_row.TollRow(data)
        row.create_row(parent=self)

        variables.TOLLS.insert(0, row)
        saveload.save_tolls()
