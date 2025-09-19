"""Toll row."""
import copy
import tkinter as tk
import tkinter.ttk as ttk
from tkinter import messagebox

from classes import toll
from gui import trips
import saveload
import variables

class TollRow(ttk.Frame):
    """A single row of toll data."""

    def __init__(self, data):
        """Initialise object."""
        self.data = data

    def create_row(self, row=2, parent=None):
        """Create a single row of toll."""
        if parent is not None:
            ttk.Frame.__init__(self, parent)
            self.frame = parent

        self.country_var = tk.StringVar()
        self.update_country_var()
        validate_country = (self.frame.register(self.validate_country), "%P")
        self.entry_country = ttk.Entry(self.frame, textvariable=self.country_var, validate="focusout", validatecommand=validate_country)
        self.entry_country.grid(column=0, row=row)

        self.start_road_var = tk.StringVar()
        self.update_start_road_var()
        validate_start_road = (self.frame.register(self.validate_start_road), "%P")
        self.entry_start_road = ttk.Entry(self.frame, textvariable=self.start_road_var, validate="focusout", validatecommand=validate_start_road, width=8)
        self.entry_start_road.grid(column=1, row=row)

        self.start_location_var = tk.StringVar()
        self.update_start_location_var()
        validate_start_location = (self.frame.register(self.validate_start_location), "%P")
        self.entry_start_location = ttk.Entry(self.frame, textvariable=self.start_location_var, validate="focusout", validatecommand=validate_start_location)
        self.entry_start_location.grid(column=2, row=row)

        self.end_road_var = tk.StringVar()
        self.update_end_road_var()
        update_end_road = (self.frame.register(self.update_end_road), "%P")
        self.entry_end_road = ttk.Entry(self.frame, textvariable=self.end_road_var, validate="focusout", validatecommand=update_end_road, width=8)
        self.entry_end_road.grid(column=3, row=row)

        self.end_location_var = tk.StringVar()
        self.update_end_location_var()
        update_end_location = (self.frame.register(self.update_end_location), "%P")
        self.entry_end_location = ttk.Entry(self.frame, textvariable=self.end_location_var, validate="focusout", validatecommand=update_end_location)
        self.entry_end_location.grid(column=4, row=row)

        self.price_var = tk.StringVar()
        self.update_price_var()
        self.frame_price = ttk.Frame(self.frame)
        self.frame_price.grid(column=5, row=row)
        validate_price = (self.frame.register(self.validate_price), "%P", "%s")
        self.entry_price = ttk.Entry(self.frame_price, textvariable=self.price_var, validate="focusout", validatecommand=validate_price, width=4)
        self.entry_price.pack(side="left")
        self.label_price = ttk.Label(self.frame_price, text="€")
        self.label_price.pack(side="left")

        self.notes_var = tk.StringVar()
        self.update_notes_var()
        update_notes = (self.frame.register(self.update_notes), "%P")
        self.entry_notes = ttk.Entry(self.frame, textvariable=self.notes_var, validate="focusout", validatecommand=update_notes)
        self.entry_notes.grid(column=6, row=row)

        self.button_delete = ttk.Button(self.frame, text="Delete")
        self.button_delete.configure(command=self.delete_toll)
        self.button_delete.grid(column=7, row=row)

    def update_country_var(self):
        """Update country_var from self.data."""
        self.country_var.set(self.data.country)

    def update_start_road_var(self):
        """Update start_road_var from self.data."""
        self.start_road_var.set(self.data.start_road)

    def update_start_location_var(self):
        """Update start_location_var from self.data."""
        self.start_location_var.set(self.data.start_location)

    def update_end_road_var(self):
        """Update end_road_var from self.data."""
        self.end_road_var.set(self.data.end_road)

    def update_end_location_var(self):
        """Update end_location_var from self.data."""
        self.end_location_var.set(self.data.end_location)

    def update_price_var(self):
        """Update price_var from self.data."""
        if self.data.price is None:
            self.price_var.set("")
        else:
            self.price_var.set(str(self.data.price))

    def update_notes_var(self):
        """Update notes_var from self.data."""
        self.notes_var.set(self.data.notes)

    def update_country_data(self):
        """Update self.data.country from country_var."""
        self.data.country = self.country_var.get()

    def update_start_road_data(self):
        """Update self.data.start_road from start_road_var."""
        self.data.start_road = self.start_road_var.get()

    def update_start_location_data(self):
        """Update self.data.start_location from start_location_var."""
        self.data.start_location = self.start_location_var.get()

    def update_end_road_data(self):
        """Update self.data.end_road from end_road_var."""
        self.data.end_road = self.end_road_var.get()

    def update_end_location_data(self):
        """Update self.data.end_location from end_location_var."""
        self.data.end_location = self.end_location_var.get()

    def update_price_data(self):
        """Update self.data.price from price_var."""
        try: self.data.price = int(self.price_var.get())
        except ValueError: self.data.price = None

    def update_notes_data(self):
        """Update self.data.notes from notes_var."""
        self.data.notes = self.notes_var.get()

    def delete_toll_row(self):
        """Delete the row from the GUI."""
        self.entry_country.destroy()
        self.entry_start_road.destroy()
        self.entry_start_location.destroy()
        self.entry_end_road.destroy()
        self.entry_end_location.destroy()
        self.frame_price.destroy()
        self.entry_notes.destroy()
        self.button_delete.destroy()

    def toll_is_used(self):
        """Return True if toll is used in a trip plan. Otherwise return False."""
        for plan in variables.TRIP_PLANS:
            for event_row in plan.events:
                if event_row.data.toll == self.data: return True

        return False

    def remove_toll_data(self):
        """Remove the toll from all data."""
        save = False
        for plan in variables.TRIP_PLANS:
            i = 0
            while i < len(plan.events):
                event_row = plan.events[i]
                if event_row.data.toll == self.data:
                    del plan.events[i]
                    save = True
                else:
                    i += 1

        if save: saveload.save_trip_plans()

    def check_deletion(self, type):
        """Check if the toll about to be deleted is used anywhere."""
        # Redundant method, delete ASAP.
        return self.give_toll_deletion_dialogue()

    def give_toll_deletion_dialogue(self):
        """Ask the user if they want to invalidate a used toll. Return False if user did not want to invalidate, otherwise return True."""
        if self.toll_is_used():
            answer = messagebox.askokcancel(f"{self.data} in Plans", f"The toll is used in plans. This action will erase it from all plans. Do you want to continue?")
            print(repr(answer))
            if False:   # Do not do anything yet.
                self.remove_toll_data()
                return True
            else:
                return False

        return True

    def delete_toll(self):
        """Delete a ferry connection."""
        if not self.give_toll_deletion_dialogue(): return

        row = self.button_delete.grid_info()["row"]
        self.delete_toll_row()

        for widget in self.frame.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] > row:
                widget.grid(row=grid["row"]-1)

        del variables.TOLLS[row - 2]
        saveload.save_tolls()

    def validate_country(self, value):
        """Validate the country given in a toll data row."""
        if value == "":
            erased = self.give_toll_deletion_dialogue()
            if not erased:
                self.update_country_var()
                return False

        self.update_country_data()
        saveload.save_tolls()
        saveload.save_trip_plans()

        return True

    def validate_start_road(self, value):
        """Validate the start_road given in a toll data row."""
        if value == "":
            erased = self.give_toll_deletion_dialogue()
            if not erased:
                self.update_start_road_var()
                return False

        self.update_start_road_data()
        saveload.save_tolls()
        saveload.save_trip_plans()

        return True

    def validate_start_location(self, value):
        """Validate the start_location given in a toll data row."""
        if value == "":
            erased = self.give_toll_deletion_dialogue()
            if not erased:
                self.update_start_location_var()
                return False

        self.update_start_location_data()
        saveload.save_tolls()
        saveload.save_trip_plans()

        return True

    def update_end_road(self, value):
        """Update the end_road given in a toll data row."""
        self.update_end_road_data()
        saveload.save_tolls()
        saveload.save_trip_plans()

        return True

    def update_end_location(self, value):
        """Update the end_location given in a toll data row."""
        self.update_end_location_data()
        saveload.save_tolls()
        saveload.save_trip_plans()

        return True

    def validate_price(self, value, prev_value):
        """Validate price given in a toll data row."""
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
            erased = self.give_toll_deletion_dialogue()
            if not erased:
                self.price_var.set(prev_value)
                self.update_price_data()
                return False

        self.update_price_var()
        saveload.save_tolls()
        return True

    def update_notes(self, value):
        """Update the notes given in a toll data row."""
        self.update_notes_data()
        saveload.save_tolls()
        return True
