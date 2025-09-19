"""Truck conversion data."""
import tkinter as tk
from tkinter import messagebox
import tkinter.ttk as ttk

from classes import truck
import saveload
import variables

class TruckConvRow(ttk.Frame):
    """A single row for conversions."""

    def __init__(self, truck):
        """Initialise object."""
        self.truck = truck
        self.total_minutes = 0
        self.distance = 0
        self.fuel = 0

    @property
    def hours(self):
        """Get the hours from total_minutes."""
        return int(self.total_minutes / 60)

    @property
    def minutes(self):
        """Get the minutes from total_minutes."""
        return self.total_minutes % 60

    def create_row(self, row=1, parent=None):
        """Create a single row of fuel price."""
        if parent is not None:
            ttk.Frame.__init__(self, parent)
            self.frame = parent

        # Move all rows further down.
        for widget in self.frame.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= row:
                widget.grid(row=grid["row"]+1)

        self.label_truck = ttk.Label(self.frame, text=str(self.truck))
        self.label_truck.grid(column=0, row=row)

        self.frame_duration = ttk.Frame(self.frame)
        self.frame_duration.grid(column=1, row=row)
        self.hours_var = tk.StringVar()
        self.update_hours_var()
        validate_hours = (self.frame.register(self.validate_hours), "%P")
        self.entry_hours = ttk.Entry(self.frame_duration, textvariable=self.hours_var, validate="focusout", validatecommand=validate_hours, width=2)
        self.entry_hours.pack(side="left")
        self.label_hours = ttk.Label(self.frame_duration, text="h")
        self.label_hours.pack(side="left")
        self.minutes_var = tk.StringVar()
        self.update_minutes_var()
        validate_minutes = (self.frame.register(self.validate_minutes), "%P")
        self.entry_minutes = ttk.Entry(self.frame_duration, textvariable=self.minutes_var, validate="focusout", validatecommand=validate_minutes, width=2)
        self.entry_minutes.pack(side="left")
        self.label_minutes = ttk.Label(self.frame_duration, text="min")
        self.label_minutes.pack(side="left")

        self.distance_var = tk.StringVar()
        self.update_distance_var()
        self.frame_distance = ttk.Frame(self.frame)
        self.frame_distance.grid(column=2, row=row)
        validate_distance = (self.frame.register(self.validate_distance), "%P")
        self.entry_distance = ttk.Entry(self.frame_distance, textvariable=self.distance_var, validate="focusout", validatecommand=validate_distance, width=5)
        self.entry_distance.pack(side="left")
        self.label_distance = ttk.Label(self.frame_distance, text="km")
        self.label_distance.pack(side="left")

        self.fuel_var = tk.StringVar()
        self.update_fuel_var()
        self.frame_fuel = ttk.Frame(self.frame)
        self.frame_fuel.grid(column=3, row=row)
        validate_fuel = (self.frame.register(self.validate_fuel), "%P")
        self.entry_fuel = ttk.Entry(self.frame_fuel, textvariable=self.fuel_var, validate="focusout", validatecommand=validate_fuel, width=7)
        self.entry_fuel.pack(side="left")
        self.label_fuel = ttk.Label(self.frame_fuel, text="l")
        self.label_fuel.pack(side="left")

    def update_hours_var(self):
        """Update hours_var from object."""
        self.hours_var.set(str(self.hours))

    def update_minutes_var(self):
        """Update minutes_var from object."""
        self.minutes_var.set(f"{self.minutes:0>2}")

    def update_distance_var(self):
        """Update garage_distance_var from object."""
        self.distance_var.set(str(self.distance))

    def update_fuel_var(self):
        """Update fuel_consumed_var from object."""
        self.fuel_var.set(f"{self.fuel:.1f}")

    def update_total_minutes_data(self):
        """Update self.total_minutes from hours_var and minutes_var."""
        self.total_minutes = int(self.hours_var.get()) * 60 + int(self.minutes_var.get())

    def update_distance_data(self):
        """Update self.distance from var."""
        self.distance = int(self.distance_var.get())

    def update_fuel_data(self):
        """Update self.fuel from var."""
        self.fuel = float(self.fuel_var.get())
        self.fuel = float(f"{self.fuel:.1f}")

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

        self.calculate_distance_from_time()
        self.calculate_fuel()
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

        self.calculate_distance_from_time()
        self.calculate_fuel()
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

        self.calculate_duration()
        self.calculate_fuel()
        return True

    def validate_fuel(self, value):
        """Validate given in a trip row."""
        float_value = None
        try:
            float_value = float(value)
            if float_value < 0: float_value = None
        except ValueError:
            pass

        if float_value is None:
            self.bell()
            self.update_fuel_var()
            return False

        self.update_fuel_data()
        self.update_fuel_var()

        self.calculate_distance_from_fuel()
        self.calculate_duration()
        return True

    def calculate_duration(self):
        """Calculate the time taken in a given distance."""
        distance_per_minute = self.truck.distance_per_minute
        if distance_per_minute is None: return

        self.total_minutes = int(self.distance / self.truck.distance_per_minute)
        self.update_hours_var()
        self.update_minutes_var()

    def calculate_distance_from_time(self):
        """Calculate the distance covered in the given duration."""
        distance_per_minute = self.truck.distance_per_minute
        if distance_per_minute is None: return

        self.distance = int(self.truck.distance_per_minute * self.total_minutes)
        self.update_distance_var()

    def calculate_distance_from_fuel(self):
        """Calculate the distance covered with given amount of fuel."""
        fuel_per_distance = self.truck.fuel_per_distance
        if fuel_per_distance is None: return

        self.distance = int(self.fuel / self.truck.fuel_per_distance)
        self.update_distance_var()

    def calculate_fuel(self):
        """Calculate the fuel required to travel a given distance."""
        fuel_per_distance = self.truck.fuel_per_distance
        if fuel_per_distance is None: return

        self.fuel = self.truck.fuel_per_distance * self.distance
        self.update_fuel_var()
        self.update_fuel_data()
