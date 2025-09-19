"""Trips class."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import trip
from gui_data import trip_row
import saveload
import variables


class TripsPage(ttk.Frame):
    """Trips page class."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)
        for trips in variables.TRIPS.values():
            for row in trips:
                row.frame = self

        self.load_page()

    def load_page(self):
        """Load the page."""
        # First row.
        self.truck_var = tk.StringVar()

        # Second row.
        self.label_avg_weight = ttk.Label(self, text=None)
        self.label_avg_weight.grid(column=2, row=1)

        self.label_total_fuel = ttk.Label(self, text=None)
        self.label_total_fuel.grid(column=3, row=1)

        self.label_total_distance = ttk.Label(self, text=None)
        self.label_total_distance.grid(column=5, row=1)

        self.label_avg_fuel_consumption = ttk.Label(self, text=None)
        self.label_avg_fuel_consumption.grid(column=10, row=1)

        self.label_total_avg_speed = ttk.Label(self, text=None)
        self.label_total_avg_speed.grid(column=11, row=1)

        # Third row.
        self.label_from = ttk.Label(self, text="From")
        self.label_from.grid(column=0, row=2)

        self.label_to = ttk.Label(self, text="To")
        self.label_to.grid(column=1, row=2)

        self.label_weight = ttk.Label(self, text="Weight")
        self.label_weight.grid(column=2, row=2)

        self.label_fuel_consumed = ttk.Label(self, text="Fuel Consumed")
        self.label_fuel_consumed.grid(column=3, row=2)

        self.label_duration = ttk.Label(self, text="Duration")
        self.label_duration.grid(column=4, row=2)

        self.label_distance = ttk.Label(self, text="Distance")
        self.label_distance.grid(column=5, row=2)

        self.label_rest_stops = ttk.Label(self, text="Rest Stops")
        self.label_rest_stops.grid(column=6, row=2)

        self.label_ferry_connections = ttk.Label(self, text="Ferry Connections")
        self.label_ferry_connections.grid(column=7, row=2)

        self.label_start_repair_cost = ttk.Label(self, text="Start Repair Price")
        self.label_start_repair_cost.grid(column=8, row=2)

        self.label_end_repair_cost = ttk.Label(self, text="End Repair Price")
        self.label_end_repair_cost.grid(column=9, row=2)

        self.label_litres_per_100km = ttk.Label(self, text="Litres / 100 km")
        self.label_litres_per_100km.grid(column=10, row=2)

        self.label_avg_speed = ttk.Label(self, text="Average Speed")
        self.label_avg_speed.grid(column=11, row=2)

        self.label_notes = ttk.Label(self, text="Notes")
        self.label_notes.grid(column=12, row=2)

        self.button_new_add = ttk.Button(self, text="Add New", command=self.add_trip)
        self.button_new_add.grid(column=13, row=2)

        # No stricter check is necessary, as it is done before the page is shown.
        if variables.TRUCKS:
            self.update_truck_selection()

    def update_truck_selection(self):
        """Update the contents of the trucks selection menu."""
        try: self.optionmenu_trucks.destroy()
        except AttributeError: pass

        trucks = []
        selected_index = None
        first_valid_index = None
        for i, row in enumerate(variables.TRUCKS):
             if row.data:
                 if first_valid_index is None:
                     first_valid_index = i
                 if selected_index is None and row.data == trip.Trip.selected_truck:
                     selected_index = len(trucks)

                 trucks.append(str(row.data))

        if selected_index is None:
            trip.Trip.selected_truck = variables.TRUCKS[first_valid_index].data
            selected_index = 0

        self.optionmenu_trucks = ttk.OptionMenu(self, self.truck_var, trucks[selected_index], *trucks, command=self.on_update_truck)
        self.optionmenu_trucks.grid(column=0, row=0, columnspan=13)
        self.on_update_truck(trucks[selected_index], selection_updated=True)

    def on_update_truck(self, truck=None, selection_updated=False):
        """Update the trip page based on the truck that was selected."""
        if truck is None: truck = self.truck_var.get()
        if not selection_updated:
            new_truck = None
            for row in variables.TRUCKS:
                if str(row.data) == truck:
                    new_truck = row.data
                    break
            else:
                raise ValueError

            if new_truck == trip.Trip.selected_truck: return
            trip.Trip.selected_truck = new_truck

        # Remove old trips to make way for new ones.
        for widget in self.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= 3:
                widget.destroy()

        truck_trips = []
        try: truck_trips = variables.TRIPS[truck]
        except KeyError: pass

        for i, row_object in enumerate(truck_trips):
            row_object.create_row(row=i+3, parent=self)
            row_object.calculate_values()

        self.update_calculations()

    def add_trip(self):
        """Add a trip."""
        # Make room for the new row.
        for widget in self.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= 3:
                widget.grid(row=grid["row"]+1)

        # Add the object.
        row = trip_row.TripRow(trip.Trip())
        row.create_row(parent=self)

        truck = self.truck_var.get()
        if truck not in variables.TRIPS:
            variables.TRIPS[truck] = []

        variables.TRIPS[truck].insert(0, row)
        saveload.save_trips()

    def update_calculations(self):
        """Update all calculations."""
        truck = trip.Trip.selected_truck
        self.label_avg_weight.configure(text=truck.avg_weight_string)
        self.label_total_fuel.configure(text=truck.total_fuel_string)
        self.label_total_distance.configure(text=truck.total_distance_string)
        self.label_avg_fuel_consumption.configure(text=truck.avg_fuel_consumption_string)
        self.label_total_avg_speed.configure(text=truck.avg_speed_string)

    def update_ferry_optionmenus(self):
        """Update all optionmenus in all trip ferry connections."""
        key = str(trip.Trip.selected_truck)
        if key not in variables.TRIPS: return

        for trip_row in variables.TRIPS[key]:
            for ferry_row in trip_row.data.ferry_connections:
                ferry_row.display_ferry_connection()

    def update_ferry_calculations(self):
        """Update all ferry-related calculations."""
        self.label_total_avg_speed.configure(text=trip.Trip.selected_truck.avg_speed_string)
        key = str(trip.Trip.selected_truck)
        if key not in variables.TRIPS: return

        for row in variables.TRIPS[key]:
            row.label_avg_speed.configure(text=row.data.avg_speed_string)

    def update_ferry_add_buttons(self):
        """Disable or enable ferry add buttons."""
        has_valid_ferry = False
        for row in variables.FERRY_CONNECTIONS:
            if row.data:
                has_valid_ferry = True
                break

        key = str(trip.Trip.selected_truck)
        if key not in variables.TRIPS:
            return

        for trip_row in variables.TRIPS[key]:
            if has_valid_ferry: trip_row.button_fc_add.configure(state="normal")
            else: trip_row.button_fc_add.configure(state="disabled")


class EmptyTripsPage(ttk.Frame):
    """Trips page class if there are no trucks."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)

        label_no_trucks = ttk.Label(self, text="You need to add at least one truck configuration before you can add trips.")
        label_no_trucks.pack()
