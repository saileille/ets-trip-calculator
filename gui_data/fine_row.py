"""Fine."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import refuel
import saveload
import variables

class FineRow(ttk.Frame):
    """A single row of fine data."""

    def __init__(self, data):
        """Initialise object."""
        self.data = data

    def create_row(self, row=2, parent=None):
        """Create a single row of fuel cost."""
        if parent is not None:
            ttk.Frame.__init__(self, parent)
            self.frame = parent

        self.name_var = tk.StringVar()
        self.update_name_var()
        update_name = (self.frame.register(self.update_name), "%P")
        self.entry_name = ttk.Entry(self.frame, textvariable=self.name_var, validate="focusout", validatecommand=update_name)
        self.entry_name.grid(column=0, row=row)

        self.cost_var = tk.StringVar()
        self.update_cost_var()
        self.frame_cost = ttk.Frame(self.frame)
        self.frame_cost.grid(column=1, row=row)
        validate_cost = (self.frame.register(self.validate_cost), "%P")
        self.entry_cost = ttk.Entry(self.frame_cost, textvariable=self.cost_var, validate="focusout", validatecommand=validate_cost, width=4)
        self.entry_cost.pack(side="left")
        self.label_cost = ttk.Label(self.frame_cost, text="€")
        self.label_cost.pack(side="left")

        self.notes_var = tk.StringVar()
        self.update_notes_var()
        update_notes = (self.frame.register(self.update_notes), "%P")
        self.entry_notes = ttk.Entry(self.frame, textvariable=self.notes_var, validate="focusout", validatecommand=update_notes)
        self.entry_notes.grid(column=2, row=row)

        self.button_delete = ttk.Button(self.frame, text="Delete")
        self.button_delete.configure(command=self.delete_fine)
        self.button_delete.grid(column=3, row=row)

    def update_name_var(self):
        """Update name_var from self.data."""
        self.name_var.set(self.data.name)

    def update_cost_var(self):
        """Update cost_var from self.data."""
        self.cost_var.set(str(self.data.cost))

    def update_notes_var(self):
        """Update notes_var from self.data."""
        self.notes_var.set(self.data.notes)

    def update_name_data(self):
        """Update self.data.name from name_var."""
        self.data.name = self.name_var.get()

    def update_cost_data(self):
        """Update self.data.cost from var."""
        self.data.cost = int(self.cost_var.get())

    def update_notes_data(self):
        """Update self.data.notes from notes_var."""
        self.data.notes = self.notes_var.get()

    def delete_fine_row(self):
        """Delete the row from the GUI."""
        self.entry_name.destroy()
        self.frame_cost.destroy()
        self.entry_notes.destroy()
        self.button_delete.destroy()

    def delete_fine(self):
        """Delete a fine."""
        row = self.button_delete.grid_info()["row"]
        self.delete_fine_row()

        for widget in self.frame.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] > row:
                widget.grid(row=grid["row"]-1)

        del variables.FINES[row - 2]

        self.frame.calculate_values()
        saveload.save_fines()

    def update_name(self, value):
        """Update the name to the program data given in a fine row."""
        self.update_name_data()
        saveload.save_fines()
        return True

    def validate_cost(self, value):
        """Validate cost given in a refuel row."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_cost_var()
            return False

        self.update_cost_data()
        self.update_cost_var()
        self.frame.calculate_values()
        saveload.save_fines()
        return True

    def update_notes(self, value):
        """Update the notes to the program data given in a refuel row."""
        self.update_notes_data()
        saveload.save_fines()
        return True
