"""Truck data."""
import tkinter as tk
from tkinter import messagebox
import tkinter.ttk as ttk

from classes import truck
import saveload
import variables

class TruckRow(ttk.Frame):
    """A single row of refuel data."""

    def __init__(self, data):
        """Initialise object."""
        self.data = data

    @property
    def truck_has_trips(self):
        """Return True if the truck has trips. Otherwise return False."""
        return str(self.data) in variables.TRIPS and variables.TRIPS[str(self.data)]

    def create_row(self, row=1, parent=None):
        """Create a single row of fuel price."""
        if parent is not None:
            ttk.Frame.__init__(self, parent)
            self.frame = parent

        self.manufacturer_var = tk.StringVar()
        self.update_manufacturer_var()
        update_manufacturer = (self.frame.register(self.update_manufacturer), "%P")
        self.entry_manufacturer = ttk.Entry(self.frame, textvariable=self.manufacturer_var, validate="focusout", validatecommand=update_manufacturer)
        self.entry_manufacturer.grid(column=0, row=row)

        self.series_var = tk.StringVar()
        self.update_series_var()
        update_series = (self.frame.register(self.update_series), "%P")
        self.entry_series = ttk.Entry(self.frame, textvariable=self.series_var, validate="focusout", validatecommand=update_series)
        self.entry_series.grid(column=1, row=row)

        self.chassis_var = tk.StringVar()
        self.update_chassis_var()
        update_chassis = (self.frame.register(self.update_chassis), "%P")
        self.entry_chassis = ttk.Entry(self.frame, textvariable=self.chassis_var, validate="focusout", validatecommand=update_chassis, width=6)
        self.entry_chassis.grid(column=2, row=row)

        self.cabin_var = tk.StringVar()
        self.update_cabin_var()
        update_cabin = (self.frame.register(self.update_cabin), "%P")
        self.entry_cabin = ttk.Entry(self.frame, textvariable=self.cabin_var, validate="focusout", validatecommand=update_cabin)
        self.entry_cabin.grid(column=3, row=row)

        self.power_var = tk.StringVar()
        self.update_power_var()
        validate_power = (self.frame.register(self.validate_power), "%P")
        self.frame_power = ttk.Frame(self.frame)
        self.frame_power.grid(column=4, row=row)
        self.entry_power = ttk.Entry(self.frame_power, textvariable=self.power_var, validate="focusout", validatecommand=validate_power, width=4)
        self.entry_power.pack(side="left")
        self.label_power = ttk.Label(self.frame_power, text="hp")
        self.label_power.pack(side="left")

        self.torque_var = tk.StringVar()
        self.update_torque_var()
        validate_torque = (self.frame.register(self.validate_torque), "%P")
        self.frame_torque = ttk.Frame(self.frame)
        self.frame_torque.grid(column=5, row=row)
        self.entry_torque = ttk.Entry(self.frame_torque, textvariable=self.torque_var, validate="focusout", validatecommand=validate_torque, width=5)
        self.entry_torque.pack(side="left")
        self.label_torque = ttk.Label(self.frame_torque, text="Nm")
        self.label_torque.pack(side="left")

        self.gearbox_var = tk.StringVar()
        self.update_gearbox_var()
        update_gearbox = (self.frame.register(self.update_gearbox), "%P")
        self.entry_gearbox = ttk.Entry(self.frame, textvariable=self.gearbox_var, validate="focusout", validatecommand=update_gearbox)
        self.entry_gearbox.grid(column=6, row=row)

        self.fuel_tank_var = tk.StringVar()
        self.update_fuel_tank_var()
        validate_fuel_tank = (self.frame.register(self.validate_fuel_tank), "%P")
        self.frame_fuel_tank = ttk.Frame(self.frame)
        self.frame_fuel_tank.grid(column=7, row=row)
        self.entry_fuel_tank = ttk.Entry(self.frame_fuel_tank, textvariable=self.fuel_tank_var, validate="focusout", validatecommand=validate_fuel_tank, width=4)
        self.entry_fuel_tank.pack(side="left")
        self.label_fuel_tank = ttk.Label(self.frame_fuel_tank, text="l")
        self.label_fuel_tank.pack(side="left")

        self.notes_var = tk.StringVar()
        self.update_notes_var()
        update_notes = (self.frame.register(self.update_notes), "%P")
        self.entry_notes = ttk.Entry(self.frame, textvariable=self.notes_var, validate="focusout", validatecommand=update_notes)
        self.entry_notes.grid(column=8, row=row)

        self.button_delete = ttk.Button(self.frame, text="Delete")
        self.button_delete.configure(command=self.delete_truck)
        self.button_delete.grid(column=9, row=row)

    def remove_truck_trips(self):
        """Remove the trips associated with this truck."""
        if str(self.data) in variables.TRIPS: del variables.TRIPS[str(self.data)]

    def give_truck_deletion_dialogue(self):
        """Ask the user if they want to invalidate a truck with trips. Return False if user did not want to invalidate, otherwise return True."""
        if self.truck_has_trips:
            answer = messagebox.askokcancel("Truck in Trips", "This action will erase all trips associated with this truck. Continue?")
            print(repr(answer))
            if False:   # Do not do anything yet.
                self.remove_truck_trips()
                return True
            else:
                return False

        return True

    def update_manufacturer_var(self):
        """Update manufacturer_var from self.data."""
        self.manufacturer_var.set(self.data.manufacturer)

    def update_series_var(self):
        """Update series_var from self.data."""
        self.series_var.set(self.data.series)

    def update_chassis_var(self):
        """Update chassis_var from self.data."""
        self.chassis_var.set(self.data.chassis)

    def update_cabin_var(self):
        """Update cabin_var from self.data."""
        self.cabin_var.set(self.data.cabin)

    def update_power_var(self):
        """Update power_var from self.data."""
        self.power_var.set(str(self.data.power))

    def update_torque_var(self):
        """Update torque_var from self.data."""
        self.torque_var.set(str(self.data.torque))

    def update_gearbox_var(self):
        """Update gearbox_var from self.data."""
        self.gearbox_var.set(self.data.gearbox)

    def update_fuel_tank_var(self):
        """Update fuel_tank_var from self.data."""
        self.fuel_tank_var.set(str(self.data.fuel_tank))

    def update_notes_var(self):
        """Update notes_var from self.data."""
        self.notes_var.set(self.data.notes)

    def update_manufacturer_data(self):
        """Update self.data.manufacturer from manufacturer_var."""
        self.data.manufacturer = self.manufacturer_var.get()

    def update_series_data(self):
        """Update self.data.series from series_var."""
        self.data.series = self.series_var.get()

    def update_chassis_data(self):
        """Update self.data.chassis from chassis_var."""
        self.data.chassis = self.chassis_var.get()

    def update_cabin_data(self):
        """Update self.data.cabin from cabin_var."""
        self.data.cabin = self.cabin_var.get()

    def update_power_data(self):
        """Update self.data.power from var."""
        self.data.power = int(self.power_var.get())

    def update_torque_data(self):
        """Update self.data.torque from var."""
        self.data.torque = int(self.torque_var.get())

    def update_gearbox_data(self):
        """Update self.data.gearbox from gearbox_var."""
        self.data.gearbox = self.gearbox_var.get()

    def update_fuel_tank_data(self):
        """Update self.data.fuel_tank from var."""
        self.data.fuel_tank = int(self.fuel_tank_var.get())

    def update_notes_data(self):
        """Update self.data.notes from notes_var."""
        self.data.notes = self.notes_var.get()

    def delete_truck_row(self):
        """Delete the row from the GUI."""
        self.entry_manufacturer.destroy()
        self.entry_series.destroy()
        self.entry_chassis.destroy()
        self.entry_cabin.destroy()
        self.frame_power.destroy()
        self.frame_torque.destroy()
        self.entry_gearbox.destroy()
        self.frame_fuel_tank.destroy()
        self.entry_notes.destroy()
        self.button_delete.destroy()

    def delete_truck(self):
        """Delete a truck."""
        if not self.give_truck_deletion_dialogue(): return

        row = self.button_delete.grid_info()["row"]
        self.delete_truck_row()

        for widget in self.frame.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] > row:
                widget.grid(row=grid["row"]-1)

        del variables.TRUCKS[row - 1]
        saveload.save_trucks()
        saveload.save_trips()

    def update_manufacturer(self, value):
        """Update the manufacturer to the program data given in a truck row."""
        if self.data.manufacturer == value: return True

        # Check if the truck can be made invalid.
        old_truck = str(self.data)
        if not value and not self.give_truck_deletion_dialogue():
            self.update_manufacturer_var()
            return False

        self.update_manufacturer_data()
        self.data.update_trip_data(old_truck)

        saveload.save_trucks()
        saveload.save_trips()
        return True

    def update_series(self, value):
        """Update the series to the program data given in a truck row."""
        if self.data.series == value: return True

        # Check if the truck can be made invalid.
        old_truck = str(self.data)
        if not value and not self.give_truck_deletion_dialogue():
            self.update_series_var()
            return False

        self.update_series_data()
        self.data.update_trip_data(old_truck)

        saveload.save_trucks()
        saveload.save_trips()
        return True

    def update_chassis(self, value):
        """Update the chassis to the program data given in a truck row."""
        if self.data.chassis == value: return True

        # Check if the truck can be made invalid.
        old_truck = str(self.data)
        if not value and not self.give_truck_deletion_dialogue():
            self.update_chassis_var()
            return False

        self.update_chassis_data()
        self.data.update_trip_data(old_truck)

        saveload.save_trucks()
        saveload.save_trips()
        return True

    def update_cabin(self, value):
        """Update the cabin to the program data given in a truck row."""
        if self.data.cabin == value: return True

        # Check if the truck can be made invalid.
        old_truck = str(self.data)
        if not value and not self.give_truck_deletion_dialogue():
            self.bell()
            self.update_cabin_var()
            return False

        self.update_cabin_data()
        self.data.update_trip_data(old_truck)

        saveload.save_trucks()
        saveload.save_trips()
        return True

    def validate_power(self, value):
        """Validate power given in a truck row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_power_var()
            return False

        if self.data.power == int_value: return True

        old_truck = str(self.data)
        self.update_power_data()
        self.update_power_var()
        self.data.update_trip_data(old_truck)

        saveload.save_trucks()
        saveload.save_trips()
        return True

    def validate_torque(self, value):
        """Validate torque given in a truck row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_torque_var()
            return False

        if self.data.torque == value: return True

        old_truck = str(self.data)
        self.update_torque_data()
        self.update_torque_var()
        self.data.update_trip_data(old_truck)

        saveload.save_trucks()
        saveload.save_trips()
        return True

    def update_gearbox(self, value):
        """Update the gearbox to the program data given in a truck row."""
        if self.data.gearbox == value: return True

        # Check if the truck can be made invalid.
        old_truck = str(self.data)
        if not value and not self.give_truck_deletion_dialogue():
            self.update_gearbox_var()
            return False

        self.update_gearbox_data()
        self.data.update_trip_data(old_truck)

        saveload.save_trucks()
        saveload.save_trips()
        return True

    def validate_fuel_tank(self, value):
        """Validate fuel_tank given in a truck row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_fuel_tank_var()
            return False

        if self.data.fuel_tank == int_value: return True

        old_truck = str(self.data)
        self.update_fuel_tank_data()
        self.update_fuel_tank_var()
        self.data.update_trip_data(old_truck)

        saveload.save_trucks()
        saveload.save_trips()
        return True

    def update_notes(self, value):
        """Update the notes to the program data given in a truck row."""
        if self.data.notes == value: return True
        self.update_notes_data()
        saveload.save_trucks()
        return True
