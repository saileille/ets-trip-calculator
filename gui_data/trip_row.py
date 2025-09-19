"""Trip data."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import trip
from gui_data import trip_ferry
import saveload
import variables

class TripRow(ttk.Frame):
    """A single row of trip data."""

    def __init__(self, data):
        """Initialise object."""
        self.data = data

    def create_row(self, row=3, parent=None):
        """Create a row for trip."""
        if parent is not None:
            ttk.Frame.__init__(self, parent)
            self.frame = parent

        self.origin_var = tk.StringVar()
        self.update_origin_var()
        update_origin = (self.frame.register(self.update_origin), "%P")
        self.entry_origin = ttk.Entry(self.frame, textvariable=self.origin_var, validate="focusout", validatecommand=update_origin)
        self.entry_origin.grid(column=0, row=row)

        self.destination_var = tk.StringVar()
        self.update_destination_var()
        update_destination = (self.frame.register(self.update_destination), "%P")
        self.entry_destination = ttk.Entry(self.frame, textvariable=self.destination_var, validate="focusout", validatecommand=update_destination)
        self.entry_destination.grid(column=1, row=row)

        self.weight_var = tk.StringVar()
        self.update_weight_var()
        self.frame_weight = ttk.Frame(self.frame)
        self.frame_weight.grid(column=2, row=row)
        validate_weight = (self.frame.register(self.validate_weight), "%P")
        self.entry_weight = ttk.Entry(self.frame_weight, textvariable=self.weight_var, validate="focusout", validatecommand=validate_weight, width=3)
        self.entry_weight.pack(side="left")
        self.label_weight = ttk.Label(self.frame_weight, text="t")
        self.label_weight.pack(side="left")

        self.fuel_consumed_var = tk.StringVar()
        self.update_fuel_consumed_var()
        self.frame_fuel_consumed = ttk.Frame(self.frame)
        self.frame_fuel_consumed.grid(column=3, row=row)
        validate_fuel_consumed = (self.frame.register(self.validate_fuel_consumed), "%P")
        self.entry_fuel_consumed = ttk.Entry(self.frame_fuel_consumed, textvariable=self.fuel_consumed_var, validate="focusout", validatecommand=validate_fuel_consumed, width=7)
        self.entry_fuel_consumed.pack(side="left")
        self.label_fuel_consumed = ttk.Label(self.frame_fuel_consumed, text="l")
        self.label_fuel_consumed.pack(side="left")

        self.hours_var = tk.StringVar()
        self.update_hours_var()
        self.minutes_var = tk.StringVar()
        self.update_minutes_var()
        self.frame_duration = ttk.Frame(self.frame)
        self.frame_duration.grid(column=4, row=row)
        validate_hours = (self.frame.register(self.validate_hours), "%P")
        self.entry_hours = ttk.Entry(self.frame_duration, textvariable=self.hours_var, validate="focusout", validatecommand=validate_hours, width=3)
        self.entry_hours.pack(side="left")
        self.label_hours = ttk.Label(self.frame_duration, text="h")
        self.label_hours.pack(side="left")
        validate_minutes = (self.frame.register(self.validate_minutes), "%P")
        self.entry_minutes = ttk.Entry(self.frame_duration, textvariable=self.minutes_var, validate="focusout", validatecommand=validate_minutes, width=2)
        self.entry_minutes.pack(side="left")
        self.label_minutes = ttk.Label(self.frame_duration, text="min")
        self.label_minutes.pack(side="left")

        self.distance_var = tk.StringVar()
        self.update_distance_var()
        self.frame_distance = ttk.Frame(self.frame)
        self.frame_distance.grid(column=5, row=row)
        validate_distance = (self.frame.register(self.validate_distance), "%P")
        self.entry_distance = ttk.Entry(self.frame_distance, textvariable=self.distance_var, validate="focusout", validatecommand=validate_distance, width=5)
        self.entry_distance.pack(side="left")
        self.label_distance = ttk.Label(self.frame_distance, text="km")
        self.label_distance.pack(side="left")

        self.rest_stops_var = tk.StringVar()
        self.update_rest_stops_var()
        validate_rest_stops = (self.frame.register(self.validate_rest_stops), "%P")
        self.entry_rest_stops = ttk.Entry(self.frame, textvariable=self.rest_stops_var, validate="focusout", validatecommand=validate_rest_stops, width=1)
        self.entry_rest_stops.grid(column=6, row=row)

        self.frame_ferry_connections = ttk.Frame(self.frame)
        self.frame_ferry_connections.grid(column=7, row=row)
        self.label_fc_origin = ttk.Label(self.frame_ferry_connections, text="From")
        self.label_fc_origin.grid(column=0, row=0)
        self.label_fc_destination = ttk.Label(self.frame_ferry_connections, text="To")
        self.label_fc_destination.grid(column=1, row=0)
        self.button_fc_add = ttk.Button(self.frame_ferry_connections, text="Add New", command=self.add_ferry_connection)
        self.update_ferry_connection_button()
        self.button_fc_add.grid(column=2, row=0)

        self.frame_start_repair_cost = ttk.Frame(self.frame)
        self.frame_start_repair_cost.grid(column=8, row=row)
        self.start_repair_cost_var = tk.StringVar()
        self.update_start_repair_cost_var()
        validate_start_repair_cost = (self.frame.register(self.validate_start_repair_cost), "%P")
        self.entry_start_repair_cost = ttk.Entry(self.frame_start_repair_cost, textvariable=self.start_repair_cost_var, validate="focusout", validatecommand=validate_start_repair_cost, width=6)
        self.entry_start_repair_cost.pack(side="left")
        self.label_start_repair_cost = ttk.Label(self.frame_start_repair_cost, text="€")
        self.label_start_repair_cost.pack(side="left")

        self.frame_end_repair_cost = ttk.Frame(self.frame)
        self.frame_end_repair_cost.grid(column=9, row=row)
        self.end_repair_cost_var = tk.StringVar()
        self.update_end_repair_cost_var()
        validate_end_repair_cost = (self.frame.register(self.validate_end_repair_cost), "%P")
        self.entry_end_repair_cost = ttk.Entry(self.frame_end_repair_cost, textvariable=self.end_repair_cost_var, validate="focusout", validatecommand=validate_end_repair_cost, width=6)
        self.entry_end_repair_cost.pack(side="left")
        self.label_end_repair_cost = ttk.Label(self.frame_end_repair_cost, text="€")
        self.label_end_repair_cost.pack(side="left")

        self.label_litres_per_100km = ttk.Label(self.frame, text=None)
        self.label_litres_per_100km.grid(column=10, row=row)

        self.label_avg_speed = ttk.Label(self.frame, text=None)
        self.label_avg_speed.grid(column=11, row=row)

        self.notes_var = tk.StringVar()
        self.update_notes_var()
        update_notes = (self.frame.register(self.update_notes), "%P")
        self.entry_notes = ttk.Entry(self.frame, textvariable=self.notes_var, validate="focusout", validatecommand=update_notes)
        self.entry_notes.grid(column=12, row=row)

        self.button_delete = ttk.Button(self.frame, text="Delete", command=self.delete_trip)
        self.button_delete.grid(column=13, row=row)

        # Add ferry connections.
        for i, ferry_row in enumerate(self.data.ferry_connections):
            ferry_row.trip = self
            ferry_row.row = i + 1
            ferry_row.create_row(self.frame_ferry_connections)

    def update_ferry_connection_button(self):
        """Check if new ferry connections can be added."""
        for row in variables.FERRY_CONNECTIONS:
            if row.data:
                self.button_fc_add.configure(state="normal")
                return

        self.button_fc_add.configure(state="disabled")


    def add_ferry_connection(self):
        """Add a ferry connection to the trip."""
        row = trip_ferry.TripFerry(self)
        # Make room for the new row.
        for widget in self.frame_ferry_connections.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= 1:
                widget.grid(row=grid["row"]+1)

        for ferry in self.data.ferry_connections:
            ferry.row += 1

        row.create_row(self.frame_ferry_connections)
        self.frame.label_total_avg_speed.configure(text=trip.Trip.selected_truck.avg_speed_string)
        self.label_avg_speed.configure(text=self.data.avg_speed_string)
        saveload.save_trips()

    def update_origin_var(self):
        """Update origin_var from self.data."""
        self.origin_var.set(self.data.origin)

    def update_destination_var(self):
        """Update destination_var from self.data."""
        self.destination_var.set(self.data.destination)

    def update_weight_var(self):
        """Update garage_weight_var from self.data."""
        self.weight_var.set(str(self.data.weight))

    def update_fuel_consumed_var(self):
        """Update fuel_consumed_var from self.data."""
        value = ""
        if self.data.fuel_consumed is not None: value = f"{self.data.fuel_consumed:.1f}"
        self.fuel_consumed_var.set(value)

    def update_hours_var(self):
        """Update hours_var from self.data."""
        self.hours_var.set(str(self.data.hours))

    def update_minutes_var(self):
        """Update minutes_var from self.data."""
        self.minutes_var.set(f"{self.data.minutes:0>2}")

    def update_distance_var(self):
        """Update garage_distance_var from self.data."""
        self.distance_var.set(str(self.data.distance))

    def update_rest_stops_var(self):
        """Update garage_rest_stops_var from self.data."""
        self.rest_stops_var.set(str(self.data.rest_stops))

    def update_start_repair_cost_var(self):
        """Update start_repair_cost_var from self.data."""
        value = ""
        if self.data.start_repair_cost is not None: value = str(self.data.start_repair_cost)
        self.start_repair_cost_var.set(value)

    def update_end_repair_cost_var(self):
        """Update end_repair_cost_var from self.data."""
        value = ""
        if self.data.end_repair_cost is not None: value = str(self.data.end_repair_cost)
        self.end_repair_cost_var.set(value)

    def update_notes_var(self):
        """Update notes_var from self.data."""
        self.notes_var.set(self.data.notes)

    def update_origin_data(self):
        """Update self.data.origin from origin_var."""
        self.data.origin = self.origin_var.get()

    def update_destination_data(self):
        """Update self.data.destination from destination_var."""
        self.data.destination = self.destination_var.get()

    def update_weight_data(self):
        """Update self.data.weight from var."""
        self.data.weight = int(self.weight_var.get())

    def update_fuel_consumed_data(self):
        """Update self.data.fuel_consumed from var."""
        value = self.fuel_consumed_var.get()
        if not value:
            self.data.fuel_consumed = None
            return

        self.data.fuel_consumed = float(value)
        self.data.fuel_consumed = float(f"{self.data.fuel_consumed:.1f}")

    def update_total_minutes_data(self):
        """Update self.data.total_minutes from hours_var and minutes_var."""
        self.data.total_minutes = int(self.hours_var.get()) * 60 + int(self.minutes_var.get())

    def update_distance_data(self):
        """Update self.data.distance from var."""
        self.data.distance = int(self.distance_var.get())

    def update_rest_stops_data(self):
        """Update self.data.rest_stops from var."""
        self.data.rest_stops = int(self.rest_stops_var.get())

    def update_start_repair_cost_data(self):
        """Update self.data.start_repair_cost from var."""
        value = self.start_repair_cost_var.get()
        if not value:
            self.data.start_repair_cost = None
            return

        self.data.start_repair_cost = int(value)

    def update_end_repair_cost_data(self):
        """Update self.data.end_repair_cost from var."""
        value = self.end_repair_cost_var.get()
        if not value:
            self.data.end_repair_cost = None
            return

        self.data.end_repair_cost = int(value)

    def update_notes_data(self):
        """Update self.data.notes from notes_var."""
        self.data.notes = self.notes_var.get()

    def delete_trip_row(self):
        """Delete the row from the GUI."""
        self.entry_origin.destroy()
        self.entry_destination.destroy()
        self.frame_weight.destroy()
        self.frame_fuel_consumed.destroy()
        self.frame_duration.destroy()
        self.frame_distance.destroy()
        self.entry_rest_stops.destroy()
        self.frame_ferry_connections.destroy()
        self.label_litres_per_100km.destroy()
        self.label_avg_speed.destroy()
        self.frame_start_repair_cost.destroy()
        self.frame_end_repair_cost.destroy()
        self.entry_notes.destroy()
        self.button_delete.destroy()

    def delete_trip(self):
        """Delete a trip."""
        row = self.button_delete.grid_info()["row"]
        self.delete_trip_row()

        for widget in self.frame.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] > row:
                widget.grid(row=grid["row"]-1)

        del variables.TRIPS[self.frame.truck_var.get()][row - 3]
        self.frame.update_calculations()
        saveload.save_trips()

    def update_origin(self, value):
        """Update the origin to the program data given in a trip row."""
        self.update_origin_data()
        saveload.save_trips()
        return True

    def update_destination(self, value):
        """Update the destination to the program data given in a trip row."""
        self.update_destination_data()
        saveload.save_trips()
        return True

    def validate_weight(self, value):
        """Validate weight given in a trip row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_weight_var()
            return False

        self.update_weight_data()
        self.update_weight_var()
        self.frame.label_avg_weight.configure(text=trip.Trip.selected_truck.avg_weight_string)
        saveload.save_trips()
        return True

    def validate_fuel_consumed(self, value):
        """Validate fuel_consumed given in a trip row."""
        float_value = None
        try:
            float_value = float(value)
            if float_value < 0: float_value = None
        except ValueError:
            pass

        if value != "" and float_value is None:
            self.bell()
            self.update_fuel_consumed_var()
            return False

        self.update_fuel_consumed_data()
        self.update_fuel_consumed_var()
        self.frame.label_total_fuel.configure(text=trip.Trip.selected_truck.total_fuel_string)
        self.label_litres_per_100km.configure(text=self.data.litres_per_100km_string)
        self.frame.label_avg_fuel_consumption.configure(text=trip.Trip.selected_truck.avg_fuel_consumption_string)
        saveload.save_trips()
        return True

    def validate_hours(self, value):
        """Validate the hours given in a trip data row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_hours_var()
            return False

        self.update_total_minutes_data()
        self.update_hours_var()
        self.frame.label_total_avg_speed.configure(text=trip.Trip.selected_truck.avg_speed_string)
        self.label_avg_speed.configure(text=self.data.avg_speed_string)
        saveload.save_trips()
        return True

    def validate_minutes(self, value):
        """Validate the minutes given in a trip data row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0 or int_value > 59: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_minutes_var()
            return False

        self.update_total_minutes_data()
        self.update_minutes_var()
        self.frame.label_total_avg_speed.configure(text=trip.Trip.selected_truck.avg_speed_string)
        self.label_avg_speed.configure(text=self.data.avg_speed_string)
        saveload.save_trips()
        return True

    def validate_distance(self, value):
        """Validate distance given in a trip row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_distance_var()
            return False

        self.update_distance_data()
        self.update_distance_var()
        self.frame.label_avg_weight.configure(text=trip.Trip.selected_truck.avg_weight_string)
        self.frame.label_total_distance.configure(text=trip.Trip.selected_truck.total_distance_string)
        self.frame.label_avg_fuel_consumption.configure(text=trip.Trip.selected_truck.avg_fuel_consumption_string)
        self.frame.label_total_avg_speed.configure(text=trip.Trip.selected_truck.avg_speed_string)
        self.calculate_values()
        saveload.save_trips()
        return True

    def validate_rest_stops(self, value):
        """Validate rest_stops given in a trip row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_rest_stops_var()
            return False

        self.update_rest_stops_data()
        self.update_rest_stops_var()
        self.frame.label_total_avg_speed.configure(text=trip.Trip.selected_truck.avg_speed_string)
        self.label_avg_speed.configure(text=self.data.avg_speed_string)
        saveload.save_trips()
        return True

    def validate_start_repair_cost(self, value):
        """Validate start_repair_cost given in a trip row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if value != "" and int_value is None:
            self.bell()
            self.update_start_repair_cost_var()
            return False

        self.update_start_repair_cost_data()
        self.update_start_repair_cost_var()
        saveload.save_trips()
        return True

    def validate_end_repair_cost(self, value):
        """Validate end_repair_cost given in a trip row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if value != "" and int_value is None:
            self.bell()
            self.update_end_repair_cost_var()
            return False

        self.update_end_repair_cost_data()
        self.update_end_repair_cost_var()
        saveload.save_trips()
        return True

    def update_notes(self, value):
        """Update the notes to the program data given in a trip row."""
        self.update_notes_data()
        saveload.save_trips()
        return True

    def calculate_values(self):
        """Calculate all values."""
        self.label_avg_speed.configure(text=self.data.avg_speed_string)
        self.label_litres_per_100km.configure(text=self.data.litres_per_100km_string)
