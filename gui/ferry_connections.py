"""Ferry connections class."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import ferry
from gui_data import ferry_row
import saveload
import variables


class FerryConnectionsPage(ttk.Frame):
    """FerryConnections page class."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)
        for row in variables.FERRY_CONNECTIONS:
            row.frame = self

        self.load_page()

    def load_page(self):
        """Load the page."""
        self.label_from = ttk.Label(self, text="From")
        self.label_from.grid(column=0, row=0)

        self.label_to = ttk.Label(self, text="To")
        self.label_to.grid(column=1, row=0)

        self.label_distance = ttk.Label(self, text="Distance")
        self.label_distance.grid(column=2, row=0)

        self.label_time = ttk.Label(self, text="Duration")
        self.label_time.grid(column=3, row=0)

        self.label_price = ttk.Label(self, text="Price")
        self.label_price.grid(column=4, row=0)

        self.label_est_distance = ttk.Label(self, text="Estimated Distance")
        self.label_est_distance.grid(column=5, row=0)

        self.label_est_time = ttk.Label(self, text="Estimated Duration")
        self.label_est_time.grid(column=6, row=0)

        self.label_est_price = ttk.Label(self, text="Estimated Price")
        self.label_est_price.grid(column=7, row=0)

        self.label_notes = ttk.Label(self, text="Notes")
        self.label_notes.grid(column=8, row=0)

        self.button_add = ttk.Button(self, text="Add New", command=self.add_ferry_connection)
        self.button_add.grid(column=9, row=0)

        # Data.
        for i, row_object in enumerate(variables.FERRY_CONNECTIONS):
            row_object.create_row(row=i+1, parent=self)

    def add_ferry_connection(self):
        """Add a new ferry connection."""
        # Make room for the new row.
        for widget in self.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= 1:
                widget.grid(row=grid["row"]+1)

        # Add the object.
        data = ferry.FerryConnection()
        row = ferry_row.FerryConnectionRow(data)
        row.create_row(parent=self)

        variables.FERRY_CONNECTIONS.insert(0, row)
        saveload.save_ferry_connections()

    def sort(self):
        """Sort the ferry connections."""
        variables.FERRY_CONNECTIONS.sort(key=lambda row: (row.data.origin, row.data.destination))
        # Delete all data rows.
        for row in variables.FERRY_CONNECTIONS:
            row.delete_ferry_row()

        # Re-add the rows in the new order.
        for i, row in enumerate(variables.FERRY_CONNECTIONS):
            row.create_row(row=i+1, parent=self)

        saveload.save_ferry_connections()
