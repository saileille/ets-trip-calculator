"""Fuel data."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import fuel_data
import saveload
import variables

class FuelDataRow(ttk.Frame):
    """A single row of fuel data."""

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
        validate_country = (self.frame.register(self.validate_country), "%P")
        self.entry_country = ttk.Entry(self.frame, textvariable=self.country_var, validate="focusout", validatecommand=validate_country)
        self.entry_country.grid(column=0, row=row)

        self.regular_price_var = tk.StringVar()
        self.update_regular_price_var()
        self.frame_regular = ttk.Frame(self.frame)
        self.frame_regular.grid(column=1, row=row)
        validate_regular_price = (self.frame.register(self.validate_regular_price), "%P")
        self.entry_regular = ttk.Entry(self.frame_regular, textvariable=self.regular_price_var, validate="focusout", validatecommand=validate_regular_price, width=4)
        self.entry_regular.pack(side="left")
        self.label_regular = ttk.Label(self.frame_regular, text="€")
        self.label_regular.pack(side="left")

        self.garage_price_var = tk.StringVar()
        self.update_garage_price_var()
        self.frame_garage = ttk.Frame(self.frame)
        self.frame_garage.grid(column=2, row=row)
        validate_garage_price = (self.frame.register(self.validate_garage_price), "%P")
        self.entry_garage = ttk.Entry(self.frame_garage, textvariable=self.garage_price_var, validate="focusout", validatecommand=validate_garage_price, width=4)
        self.entry_garage.pack(side="left")
        self.label_garage = ttk.Label(self.frame_garage, text="€")
        self.label_garage.pack(side="left")

        self.notes_var = tk.StringVar()
        self.update_notes_var()
        update_notes = (self.frame.register(self.update_notes), "%P")
        self.entry_notes = ttk.Entry(self.frame, textvariable=self.notes_var, validate="focusout", validatecommand=update_notes)
        self.entry_notes.grid(column=3, row=row)

        self.button_delete = ttk.Button(self.frame, text="Delete")
        self.button_delete.configure(command=self.delete_fuel_price)
        self.button_delete.grid(column=4, row=row)

    def update_country_var(self):
        """Update country_var from self.data."""
        self.country_var.set(self.data.country)

    def update_regular_price_var(self):
        """Update regular_price_var from self.data."""
        if self.data.regular_price is None:
            self.regular_price_var.set("")
        else:
            self.regular_price_var.set(f"{self.data.regular_price:.2f}")

    def update_garage_price_var(self):
        """Update garage_price_var from self.data."""
        if self.data.garage_price is None:
            self.garage_price_var.set("")
        else:
            self.garage_price_var.set(f"{self.data.garage_price:.2f}")

    def update_notes_var(self):
        """Update notes_var from self.data."""
        self.notes_var.set(self.data.notes)

    def update_country_data(self):
        """Update self.data.country from country_var."""
        self.data.country = self.country_var.get()

    def update_regular_price_data(self):
        """Update self.data.regular_price from regular_price_var."""
        var = self.regular_price_var.get()
        if var == "":
            self.data.regular_price = None
            return

        self.data.regular_price = float(var)
        self.data.regular_price = float(f"{self.data.regular_price:.2f}")

    def update_garage_price_data(self):
        """Update self.data.garage_price from garage_price_var."""
        var = self.garage_price_var.get()
        if var == "":
            self.data.garage_price = None
            return

        self.data.garage_price = float(var)
        self.data.garage_price = float(f"{self.data.garage_price:.2f}")

    def update_notes_data(self):
        """Update self.data.notes from notes_var."""
        self.data.notes = self.notes_var.get()

    def delete_fuel_row(self):
        """Delete the row from the GUI."""
        self.entry_country.destroy()
        self.frame_regular.destroy()
        self.frame_garage.destroy()
        self.entry_notes.destroy()
        self.button_delete.destroy()

    def delete_fuel_price(self):
        """Delete a fuel price."""
        row = self.button_delete.grid_info()["row"]
        self.delete_fuel_row()

        for widget in self.frame.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] > row:
                widget.grid(row=grid["row"]-1)

        del variables.FUEL_PRICES[row - 2]
        saveload.save_fuel_prices()
        self.frame.label_avg_price.configure(text=fuel_data.FuelData.get_average_price_string())

    def validate_country(self, value):
        """Validate the country given in a fuel price data row."""
        if value == self.data.country: return True
        for row in variables.FUEL_PRICES:
            if value == row.data.country:
                self.update_country_var()
                self.bell()
                return False

        self.update_country_data()
        saveload.save_fuel_prices()
        return True

    def validate_regular_price(self, value):
        """Validate regular_price given in a fuel price data row."""
        float_value = None
        try:
            float_value = float(value)
            if float_value < 0: float_value = None
        except ValueError:
            pass

        if value != "" and float_value is None:
            self.bell()
            self.update_regular_price_var()
            return False

        self.update_regular_price_data()
        self.update_regular_price_var()

        self.frame.label_avg_price.configure(text=fuel_data.FuelData.get_average_price_string())
        saveload.save_fuel_prices()
        return True

    def validate_garage_price(self, value):
        """Validate garage_price given in a fuel price data row."""
        float_value = None
        try:
            float_value = float(value)
            if float_value < 0: float_value = None
        except ValueError:
            pass

        if value != "" and float_value is None:
            self.bell()
            self.update_garage_price_var()
            return False

        self.update_garage_price_data()
        self.update_garage_price_var()

        self.frame.label_avg_price.configure(text=fuel_data.FuelData.get_average_price_string())
        saveload.save_fuel_prices()
        return True

    def update_notes(self, value):
        """Update notes given in a fuel price data row."""
        self.update_notes_data()
        saveload.save_fuel_prices()
        return True
