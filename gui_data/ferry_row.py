"""Ferry row."""
import copy
import tkinter as tk
import tkinter.ttk as ttk
from tkinter import messagebox

from classes import ferry
from gui import trips
import saveload
import variables

class FerryConnectionRow(ttk.Frame):
    """A single row of ferry connection data."""

    def __init__(self, data):
        """Initialise object."""
        self.data = data

    def create_row(self, row=1, parent=None):
        """Create a single row of ferry connection."""
        if parent is not None:
            ttk.Frame.__init__(self, parent)
            self.frame = parent

        self.origin_var = tk.StringVar()
        self.update_origin_var()
        validate_origin = (self.frame.register(self.validate_origin), "%P")
        self.entry_origin = ttk.Entry(self.frame, textvariable=self.origin_var, validate="focusout", validatecommand=validate_origin)
        self.entry_origin.grid(column=0, row=row)

        self.destination_var = tk.StringVar()
        self.update_destination_var()
        validate_destination = (self.frame.register(self.validate_destination), "%P")
        self.entry_destination = ttk.Entry(self.frame, textvariable=self.destination_var, validate="focusout", validatecommand=validate_destination)
        self.entry_destination.grid(column=1, row=row)

        self.distance_var = tk.StringVar()
        self.update_distance_var()
        self.frame_distance = ttk.Frame(self.frame)
        self.frame_distance.grid(column=2, row=row)
        validate_distance = (self.frame.register(self.validate_distance), "%P", "%s")
        self.entry_distance = ttk.Entry(self.frame_distance, textvariable=self.distance_var, validate="focusout", validatecommand=validate_distance, width=4)
        self.entry_distance.pack(side="left")
        self.label_distance = ttk.Label(self.frame_distance, text="km")
        self.label_distance.pack(side="left")

        self.hours_var = tk.StringVar()
        self.update_hours_var()
        self.frame_time = ttk.Frame(self.frame)
        self.frame_time.grid(column=3, row=row)
        validate_hours = (self.frame.register(self.validate_hours), "%P")
        self.entry_hours = ttk.Entry(self.frame_time, textvariable=self.hours_var, validate="focusout", validatecommand=validate_hours, width=2)
        self.entry_hours.pack(side="left")

        self.label_hours = ttk.Label(self.frame_time, text="h")
        self.label_hours.pack(side="left")

        self.minutes_var = tk.StringVar()
        self.update_minutes_var()
        validate_minutes = (self.frame.register(self.validate_minutes), "%P")
        self.entry_minutes = ttk.Entry(self.frame_time, textvariable=self.minutes_var, validate="focusout", validatecommand=validate_minutes, width=2)
        self.entry_minutes.pack(side="left")

        self.label_minutes = ttk.Label(self.frame_time, text="min")
        self.label_minutes.pack(side="left")

        self.price_var = tk.StringVar()
        self.update_price_var()
        self.frame_price = ttk.Frame(self.frame)
        self.frame_price.grid(column=4, row=row)
        validate_price = (self.frame.register(self.validate_price), "%P", "%s")
        self.entry_price = ttk.Entry(self.frame_price, textvariable=self.price_var, validate="focusout", validatecommand=validate_price, width=4)
        self.entry_price.pack(side="left")
        self.label_price = ttk.Label(self.frame_price, text="€")
        self.label_price.pack(side="left")

        self.label_est_distance = ttk.Label(self.frame, text=self.data.est_distance_string)
        self.label_est_distance.grid(column=5, row=row)

        self.label_est_time = ttk.Label(self.frame, text=self.data.est_duration_string)
        self.label_est_time.grid(column=6, row=row)

        self.label_est_price = ttk.Label(self.frame, text=self.data.est_price_string)
        self.label_est_price.grid(column=7, row=row)

        self.notes_var = tk.StringVar()
        self.update_notes_var()
        update_notes = (self.frame.register(self.update_notes), "%P")
        self.entry_notes = ttk.Entry(self.frame, textvariable=self.notes_var, validate="focusout", validatecommand=update_notes)
        self.entry_notes.grid(column=8, row=row)

        self.button_delete = ttk.Button(self.frame, text="Delete")
        self.button_delete.configure(command=self.delete_ferry_connection)
        self.button_delete.grid(column=9, row=row)

    def update_origin_var(self):
        """Update origin_var from self.data."""
        self.origin_var.set(self.data.origin)

    def update_destination_var(self):
        """Update destination_var from self.data."""
        self.destination_var.set(self.data.destination)

    def update_distance_var(self):
        """Update distance_var from self.data."""
        if self.data.distance is None:
            self.distance_var.set("")
        else:
            self.distance_var.set(str(self.data.distance))

    def update_hours_var(self):
        """Update hours_var from self.data."""
        if self.data.hours is None:
            self.hours_var.set("")
        else:
            self.hours_var.set(str(self.data.hours))

    def update_minutes_var(self):
        """Update minutes_var from self.data."""
        if self.data.minutes is None:
            self.minutes_var.set("")
        else:
            self.minutes_var.set(f"{self.data.minutes:0>2}")

    def update_price_var(self):
        """Update price_var from self.data."""
        if self.data.price is None:
            self.price_var.set("")
        else:
            self.price_var.set(str(self.data.price))

    def update_notes_var(self):
        """Update notes_var from self.data."""
        self.notes_var.set(self.data.notes)

    def update_origin_data(self):
        """Update self.data.origin from origin_var."""
        self.data.origin = self.origin_var.get()

    def update_destination_data(self):
        """Update self.data.destination from destination_var."""
        self.data.destination = self.destination_var.get()

    def update_distance_data(self):
        """Update self.data.distance from distance_var."""
        try: self.data.distance = int(self.distance_var.get())
        except ValueError: self.data.distance = None

    def update_total_minutes_data(self):
        """Update self.data.total_minutes from hours_var and minutes_var."""
        try: self.data.total_minutes = int(self.hours_var.get()) * 60 + int(self.minutes_var.get())
        except ValueError: self.data.total_minutes = None

    def update_price_data(self):
        """Update self.data.price from price_var."""
        try: self.data.price = int(self.price_var.get())
        except ValueError: self.data.price = None

    def update_notes_data(self):
        """Update self.data.notes from notes_var."""
        self.data.notes = self.notes_var.get()

    def delete_ferry_row(self):
        """Delete the row from the GUI."""
        self.entry_origin.destroy()
        self.entry_destination.destroy()
        self.frame_distance.destroy()
        self.frame_time.destroy()
        self.frame_price.destroy()
        self.label_est_distance.destroy()
        self.label_est_time.destroy()
        self.label_est_price.destroy()
        self.entry_notes.destroy()
        self.button_delete.destroy()

    def ferry_is_used(self):
        """Return True if ferry connection is used in a trip or trip plan. Otherwise return False."""
        for trips in variables.TRIPS.values():
            for row in trips:
                for ferry_row in row.data.ferry_connections:
                    if ferry_row.ferry == self.data: return True

        for plan in variables.TRIP_PLANS:
            for event_row in plan.events:
                if event_row.data.ferry == self.data: return True

        return False

    def remove_ferry_data(self):
        """Remove the ferry from all data."""
        saves = set()
        for trips in variables.TRIPS.values():
            for row in trips:
                i = 0
                while i < len(row.data.ferry_connections):
                    ferry_row = row.data.ferry_connections[i]
                    if ferry_row.ferry == self.data:
                        del row.data.ferry_connections[i]
                        saves.add(saveload.save_trips)
                    else:
                        i += 1

        for plan in variables.TRIP_PLANS:
            i = 0
            while i < len(plan.events):
                event_row = plan.events[i]
                if event_row.data.ferry == self.data:
                    del plan.events[i]
                    saves.add(saveload.save_trip_plans)
                else:
                    i += 1

        for save in saves: save()

    def check_deletion(self, type):
        """Check if the ferry connection about to be deleted and its mirror is used anywhere."""
        ferries = [self]
        mirror = self.data.mirror
        if mirror is not None:
            if type == "delete":
                if not mirror.data.is_valid_without_mirror: ferries.append(mirror)
            elif type == "value_change":
                if not mirror.data: ferries.append(mirror)
            else:
                raise TypeError # No other values for type allowed.

        ferry_deleted = False
        for ferry_row in ferries:
            deleted = ferry_row.give_ferry_deletion_dialogue()
            if deleted: ferry_deleted = True
            else: break

        return ferry_deleted

    def give_ferry_deletion_dialogue(self):
        """Ask the user if they want to invalidate a used ferry connection. Return False if user did not want to invalidate, otherwise return True."""
        if self.ferry_is_used():
            answer = messagebox.askokcancel(f"{self.data} in Trips", f"The {self.data} connection is used in trips. This action will erase it from all trips and plans. Do you want to continue?")
            print(repr(answer))
            if False:   # Do not do anything yet.
                self.remove_ferry_data()
                return True
            else:
                return False

        return True

    def delete_ferry_connection(self):
        """Delete a ferry connection."""
        if not self.check_deletion("delete"): return

        row = self.button_delete.grid_info()["row"]
        self.delete_ferry_row()

        for widget in self.frame.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] > row:
                widget.grid(row=grid["row"]-1)

        del variables.FERRY_CONNECTIONS[row - 1]
        saveload.save_ferry_connections()

    def validate_origin(self, value):
        """Validate the origin given in a ferry connection data row."""
        if value == "":
            erased = self.check_deletion("delete")
            if not erased:
                self.update_origin_var()
                return False

        destination = self.data.destination
        for row in variables.FERRY_CONNECTIONS:
            if self.data != row.data and value == row.data.origin and destination == row.data.destination:
                self.update_origin_var()
                self.bell()
                return False

        self.update_origin_data()
        saveload.save_ferry_connections()
        saveload.save_trips()
        saveload.save_trip_plans()
        FerryConnectionRow.update_estimates()

        return True

    def validate_destination(self, value):
        """Validate the destination given in a ferry connection data row."""
        if value == "":
            erased = self.check_deletion("delete")
            if not erased:
                self.update_destination_var()
                return False

        origin = self.data.origin
        for row in variables.FERRY_CONNECTIONS:
            if self.data != row.data and value == row.data.destination and origin == row.data.origin:
                self.update_destination_var()
                self.bell()
                return False

        self.update_destination_data()
        saveload.save_ferry_connections()
        saveload.save_trips()
        saveload.save_trip_plans()
        FerryConnectionRow.update_estimates()

        return True

    def validate_distance(self, value, prev_value):
        """Validate the distance given in a ferry connection data row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if value != "" and int_value is None:
            self.bell()
            self.update_distance_var()
            return False

        self.data.distance = int_value
        if not self.data:
            erased = self.check_deletion("value_change")
            if not erased:
                self.distance_var.set(prev_value)
                self.update_distance_data()
                return False

        self.update_distance_var()
        saveload.save_ferry_connections()
        FerryConnectionRow.update_estimates()

        return True

    def validate_hours(self, value):
        """Validate the hours given in a ferry connection data row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if value != "" and int_value is None:
            self.bell()
            self.update_hours_var()
            return False

        ferry_backup = copy.copy(self.data)
        self.update_total_minutes_data()
        if not self.data:
            erased = self.check_deletion("value_change")
            if not erased:
                self.data.total_minutes = ferry_backup.total_minutes
                self.update_hours_var()
                self.update_minutes_var()
                return False

        if int_value is None: # Remove minutes as well.
            self.update_minutes_var()
            saveload.save_ferry_connections()
            FerryConnectionRow.update_estimates()
            return True

        self.data = ferry_backup
        minutes = self.minutes_var.get()
        if minutes != "":
            self.update_total_minutes_data()
            self.update_hours_var()
            saveload.save_ferry_connections()
            FerryConnectionRow.update_estimates()

        return True

    def validate_minutes(self, value):
        """Validate the minutes given in a ferry connection data row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0 or int_value > 59: int_value = None
        except ValueError:
            pass

        if value != "" and int_value is None:
            self.bell()
            self.update_minutes_var()
            return False

        ferry_backup = copy.copy(self.data)
        self.update_total_minutes_data()
        if not self.data:
            erased = self.check_deletion("value_change")
            if not erased:
                self.data.total_minutes = ferry_backup.total_minutes
                self.update_hours_var()
                self.update_minutes_var()
                return False

        if int_value is None: # Remove hours as well.
            self.update_hours_var()
            saveload.save_ferry_connections()
            FerryConnectionRow.update_estimates()

            return True

        self.data = ferry_backup
        hours = self.hours_var.get()
        if hours != "":
            self.update_total_minutes_data()
            self.update_minutes_var()
            saveload.save_ferry_connections()
            FerryConnectionRow.update_estimates()

        return True

    def validate_price(self, value, prev_value):
        """Validate price given in a refuel row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if value != "" and int_value is None:
            self.bell()
            self.update_price_var()
            return False

        self.data.price = int_value
        if not self.data:
            erased = self.check_deletion("value_change")
            if not erased:
                self.price_var.set(prev_value)
                self.update_price_data()
                return False

        self.update_price_var()
        saveload.save_ferry_connections()
        FerryConnectionRow.update_estimates()
        return True

    def update_notes(self, value):
        """Update the notes given in a ferry connection data row."""
        self.update_notes_data()
        saveload.save_ferry_connections()
        return True

    @staticmethod
    def update_estimates():
        """Update the estimations."""
        for row in variables.FERRY_CONNECTIONS:
            row.label_est_distance.configure(text=row.data.est_distance_string)
            row.label_est_time.configure(text=row.data.est_duration_string)
            row.label_est_price.configure(text=row.data.est_price_string)
