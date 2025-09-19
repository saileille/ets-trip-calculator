"""Ferry row."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import trip
import saveload
import variables

class TripFerry(ttk.Frame):
    """A single row of ferry connection data in a trip."""

    def __init__(self, trip=None, row=1):
        """Initialise object."""
        self.trip = trip
        self.row = row
        self.ferry = None

    def create_row(self, parent=None):
        """Create a single row of ferry connection."""
        if parent is not None:
            ttk.Frame.__init__(self, parent)
            self.frame = parent

        self.origin_var = tk.StringVar()
        self.destination_var = tk.StringVar()

        if self.ferry:
            self.display_ferry_connection()
        else:
            self.update_origin_selection()
            self.trip.data.ferry_connections.insert(self.row-1, self)

        self.button_delete = ttk.Button(self.frame, text="Delete", command=self.delete_ferry_connection)
        self.button_delete.grid(column=2, row=self.row)

    def display_ferry_connection(self):
        """Display an already existing ferry connection."""
        self.update_origin_selection(call_origin_update=False)
        self.origin_var.set(self.ferry.origin)
        self.on_origin_update(self.ferry.origin, call_destination_update=False)
        self.destination_var.set(self.ferry.destination)

    def update_origin_selection(self, call_origin_update=True):
        """Update the contents of the origin selection menu."""
        try: self.optionmenu_origin.destroy()
        except AttributeError: pass

        origins = set()
        for row in variables.FERRY_CONNECTIONS:
            if row.data:
                origins.add(row.data.origin)

        origins = sorted(list(origins))
        self.optionmenu_origin = ttk.OptionMenu(self.frame, self.origin_var, origins[0], *origins, command=self.on_origin_update)
        self.optionmenu_origin.grid(column=0, row=self.row)

        if call_origin_update: self.on_origin_update(origins[0])

    def on_origin_update(self, origin=None, call_destination_update=True):
        """Update the contents of the destination selection menu."""
        if origin is None: origin = self.origin_var.get()
        if call_destination_update and self.ferry is not None and origin == self.ferry.origin: return

        try: self.optionmenu_destination.destroy()
        except AttributeError: pass

        destinations = []
        for row in variables.FERRY_CONNECTIONS:
            if row.data and row.data.origin == origin:
                destinations.append(row.data.destination)

        self.optionmenu_destination = ttk.OptionMenu(self.frame, self.destination_var, destinations[0], *destinations, command=self.on_destination_update)
        self.optionmenu_destination.grid(column=1, row=self.row)

        if call_destination_update: self.on_destination_update(destinations[0], origin)

    def on_destination_update(self, destination=None, origin=None):
        """Update the ferry connection based on the origin and destination selected."""
        if destination is None: destination = self.destination_var.get()
        if origin is None: origin = self.origin_var.get()
        if self.ferry and origin == self.ferry.origin and destination == self.ferry.destination: return

        for row in variables.FERRY_CONNECTIONS:
            if row.data.origin == origin and row.data.destination == destination:
                self.ferry = row.data
                break
        else:
            raise ValueError

        self.trip.frame.update_ferry_calculations()
        saveload.save_trips()

    def delete_ferry_row(self):
        """Delete the row from the GUI."""
        self.optionmenu_origin.destroy()
        self.optionmenu_destination.destroy()
        self.button_delete.destroy()

    def delete_ferry_connection(self):
        """Delete a ferry connection."""
        row = self.button_delete.grid_info()["row"]
        if row != self.row: raise IndexError

        self.delete_ferry_row()

        for widget in self.frame.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] > row: widget.grid(row=grid["row"]-1)

        del self.trip.data.ferry_connections[row - 1]
        for i, row in enumerate(self.trip.data.ferry_connections):
            row.row = i + 1

        self.trip.frame.label_total_avg_speed.configure(text=trip.Trip.selected_truck.avg_speed_string)
        self.trip.label_avg_speed.configure(text=self.trip.data.avg_speed_string)
        saveload.save_trips()
