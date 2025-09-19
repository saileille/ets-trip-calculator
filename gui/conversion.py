"""Conversion class."""
import tkinter as tk
import tkinter.ttk as ttk

from gui_data import truck_conv_row
import variables


class ConversionPage(ttk.Frame):
    """Conversion page class."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)
        self.trucks = []

        self.load_page()

    def load_page(self):
        """Load the page."""
        self.label_truck = ttk.Label(self, text="Truck")
        self.label_truck.grid(column=0, row=0)

        self.label_duration = ttk.Label(self, text="Duration")
        self.label_duration.grid(column=1, row=0)

        self.label_distance = ttk.Label(self, text="Distance")
        self.label_distance.grid(column=2, row=0)

        self.label_fuel = ttk.Label(self, text="Fuel")
        self.label_fuel.grid(column=3, row=0)

        self.load_trucks()

    def load_trucks(self):
        """Add trucks in the page."""
        # Clear the previous ones.
        self.trucks = []
        for widget in self.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= 1:
                widget.destroy()

        for i, truck_row in enumerate(variables.TRUCKS):
            if str(truck_row.data) not in variables.TRIPS:
                continue

            truck_conv = truck_conv_row.TruckConvRow(truck_row.data)
            truck_conv.create_row(row=i+1, parent=self)
            self.trucks.append(truck_conv)
