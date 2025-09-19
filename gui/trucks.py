"""Truck page."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import truck
from gui_data import truck_row
import saveload
import variables

class TruckPage(ttk.Frame):
    """Truck page class."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)
        self.load_page()

    def load_page(self):
        """Load the page."""
        # First row.
        self.label_manufacturer = ttk.Label(self, text="Manufacturer")
        self.label_manufacturer.grid(column=0, row=0)

        self.label_series = ttk.Label(self, text="Series")
        self.label_series.grid(column=1, row=0)

        self.label_chassis = ttk.Label(self, text="Chassis")
        self.label_chassis.grid(column=2, row=0)

        self.label_cabin = ttk.Label(self, text="Cabin")
        self.label_cabin.grid(column=3, row=0)

        self.label_power = ttk.Label(self, text="Power")
        self.label_power.grid(column=4, row=0)

        self.label_torque = ttk.Label(self, text="Torque")
        self.label_torque.grid(column=5, row=0)

        self.label_gearbox = ttk.Label(self, text="Gearbox")
        self.label_gearbox.grid(column=6, row=0)

        self.label_fuel_tank = ttk.Label(self, text="Fuel Tank")
        self.label_fuel_tank.grid(column=7, row=0)

        self.label_notes = ttk.Label(self, text="Notes")
        self.label_notes.grid(column=8, row=0)

        self.button_new_add = ttk.Button(self, text="Add New", command=self.add_truck)
        self.button_new_add.grid(column=9, row=0)

        # Data.
        for i, row_object in enumerate(variables.TRUCKS):
            row_object.create_row(row=i+1, parent=self)

    def add_truck(self):
        """Add a refuel event."""
        # Make room for the new row.
        for widget in self.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= 1:
                widget.grid(row=grid["row"]+1)

        # Add the object.
        data = truck.Truck()
        row = truck_row.TruckRow(data)
        row.create_row(parent=self)

        variables.TRUCKS.insert(0, row)
        saveload.save_trucks()

    def sort(self):
        """Sort the trucks."""
        variables.TRUCKS.sort(key=lambda row: str(row.data))
        # Delete all data rows.
        for row in variables.TRUCKS:
            row.delete_truck_row()

        # Re-add the rows in the new order.
        for i, row in enumerate(variables.TRUCKS):
            row.create_row(row=i+1, parent=self)

        saveload.save_trucks()
