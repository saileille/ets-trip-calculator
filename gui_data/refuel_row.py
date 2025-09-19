"""Refuel data."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import refuel
import saveload
import variables

class RefuelRow(ttk.Frame):
    """A single row of refuel data."""

    def __init__(self, data):
        """Initialise object."""
        self.data = data

    def create_row(self, row=2, parent=None):
        """Create a single row of fuel price."""
        if parent is not None:
            ttk.Frame.__init__(self, parent)
            self.frame = parent

        self.country_var = tk.StringVar()
        self.update_country_var()
        update_country = (self.frame.register(self.update_country), "%P")
        self.entry_country = ttk.Entry(self.frame, textvariable=self.country_var, validate="focusout", validatecommand=update_country)
        self.entry_country.grid(column=0, row=row)

        self.litres_var = tk.StringVar()
        self.update_litres_var()
        self.frame_litres = ttk.Frame(self.frame)
        self.frame_litres.grid(column=1, row=row)
        validate_litres = (self.frame.register(self.validate_litres), "%P")
        self.entry_litres = ttk.Entry(self.frame_litres, textvariable=self.litres_var, validate="focusout", validatecommand=validate_litres, width=7)
        self.entry_litres.pack(side="left")
        self.label_litres = ttk.Label(self.frame_litres, text="l")
        self.label_litres.pack(side="left")

        self.price_var = tk.StringVar()
        self.update_price_var()
        self.frame_price = ttk.Frame(self.frame)
        self.frame_price.grid(column=2, row=row)
        validate_price = (self.frame.register(self.validate_price), "%P")
        self.entry_price = ttk.Entry(self.frame_price, textvariable=self.price_var, validate="focusout", validatecommand=validate_price, width=4)
        self.entry_price.pack(side="left")
        self.label_price = ttk.Label(self.frame_price, text="€")
        self.label_price.pack(side="left")

        self.notes_var = tk.StringVar()
        self.update_notes_var()
        update_notes = (self.frame.register(self.update_notes), "%P")
        self.entry_notes = ttk.Entry(self.frame, textvariable=self.notes_var, validate="focusout", validatecommand=update_notes)
        self.entry_notes.grid(column=3, row=row)

        self.button_delete = ttk.Button(self.frame, text="Delete")
        self.button_delete.configure(command=self.delete_refuel_event)
        self.button_delete.grid(column=4, row=row)

    def update_country_var(self):
        """Update country_var from self.data."""
        self.country_var.set(self.data.country)

    def update_litres_var(self):
        """Update litres_var from self.data."""
        self.litres_var.set(f"{self.data.litres:.2f}")

    def update_price_var(self):
        """Update price_var from self.data."""
        self.price_var.set(str(self.data.price))

    def update_notes_var(self):
        """Update notes_var from self.data."""
        self.notes_var.set(self.data.notes)

    def update_country_data(self):
        """Update self.data.country from country_var."""
        self.data.country = self.country_var.get()

    def update_litres_data(self):
        """Update self.data.litres from var."""
        self.data.litres = float(self.litres_var.get())
        self.data.litres = float(f"{self.data.litres:.2f}")

    def update_price_data(self):
        """Update self.data.price from var."""
        self.data.price = int(self.price_var.get())

    def update_notes_data(self):
        """Update self.data.notes from notes_var."""
        self.data.notes = self.notes_var.get()

    def delete_refuel_row(self):
        """Delete the row from the GUI."""
        self.entry_country.destroy()
        self.frame_litres.destroy()
        self.frame_price.destroy()
        self.entry_notes.destroy()
        self.button_delete.destroy()

    def delete_refuel_event(self):
        """Delete a refuel event."""
        row = self.button_delete.grid_info()["row"]
        self.delete_refuel_row()

        for widget in self.frame.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] > row:
                widget.grid(row=grid["row"]-1)

        del variables.REFUELS[row - 2]
        saveload.save_refuels()
        self.frame.label_avg_price.configure(text=refuel.RefuelEvent.get_average_price_string())

    def update_country(self, value):
        """Update the country to the program data given in a refuel row."""
        self.update_country_data()
        saveload.save_refuels()
        return True

    def validate_litres(self, value):
        """Validate litres given in a refuel row."""
        float_value = None
        try:
            float_value = float(value)
            if float_value < 0: float_value = None
        except ValueError:
            pass

        if float_value is None:
            self.bell()
            self.update_litres_var()
            return False

        self.update_litres_data()
        self.update_litres_var()

        self.frame.label_avg_price.configure(text=refuel.RefuelEvent.get_average_price_string())
        saveload.save_refuels()
        return True

    def validate_price(self, value):
        """Validate price given in a refuel row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_price_var()
            return False

        self.update_price_data()
        self.update_price_var()
        self.frame.label_avg_price.configure(text=refuel.RefuelEvent.get_average_price_string())
        saveload.save_refuels()
        return True

    def update_notes(self, value):
        """Update the notes to the program data given in a refuel row."""
        self.update_notes_data()
        saveload.save_refuels()
        return True
