"""Fuel data page."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import fuel_data
from gui import start
from gui_data import fuel_row
import saveload
import variables


class FuelDataPage(ttk.Frame):
    """FuelData page class."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)
        for row in variables.FUEL_PRICES:
            row.frame = self

        self.load_page()

    def load_page(self):
        """Load the page."""
        # First row.
        self.label_average = ttk.Label(self, text="Average")
        self.label_average.grid(column=0, row=0)

        self.label_avg_price = ttk.Label(self, text=fuel_data.FuelData.get_average_price_string())
        self.label_avg_price.grid(column=1, row=0, columnspan=3)

        self.button_add = ttk.Button(self, text="Add New", command=self.add_fuel_price)
        self.button_add.grid(column=4, row=0)

        # Second row.
        self.label_country = ttk.Label(self, text="Country")
        self.label_country.grid(column=0, row=1)

        self.label_regular = ttk.Label(self, text="Regular")
        self.label_regular.grid(column=1, row=1)

        self.label_garage = ttk.Label(self, text="Garage")
        self.label_garage.grid(column=2, row=1)

        self.label_notes = ttk.Label(self, text="Notes")
        self.label_notes.grid(column=3, row=1)

        # Data.
        for i, row_object in enumerate(variables.FUEL_PRICES):
            row_object.create_row(row=i+2, parent=self)

    def add_fuel_price(self):
        """Add fuel price data for a country."""
        # Make room for the new row.
        for widget in self.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= 2:
                widget.grid(row=grid["row"]+1)

        # Add the object.
        data = fuel_data.FuelData()
        row = fuel_row.FuelDataRow(data)
        row.create_row(parent=self)

        variables.FUEL_PRICES.insert(0, row)
        saveload.save_fuel_prices()

    def sort(self):
        """Sort the fuel data."""
        variables.FUEL_PRICES.sort(key=lambda row: row.data.country)
        # Delete all data rows.
        for row in variables.FUEL_PRICES:
            row.delete_fuel_row()

        # Re-add the rows in the new order.
        for i, row in enumerate(variables.FUEL_PRICES):
            row.create_row(row=i+2, parent=self)

        saveload.save_fuel_prices()
