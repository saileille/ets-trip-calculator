"""Trip event row."""
import tkinter as tk
import tkinter.ttk as ttk

import saveload
import variables

class TripEventRow(ttk.Frame):
    """An event row in trip plan."""

    def __init__(self, data, plan, row=None):
        """Initialise object."""
        self.data = data
        self.plan = plan
        self.row = row

    def create_row(self, parent=None, is_new=True):
        """Create a single row of ferry connection."""
        if parent is not None:
            ttk.Frame.__init__(self, parent.frame_events)
            self.frame = parent

        self.frame_distance = ttk.Frame(self.frame.frame_events)
        self.frame_distance.grid(column=0, row=self.row)
        self.distance_var = tk.StringVar()
        self.update_distance_var()
        validate_distance = (self.register(self.validate_distance), "%P")
        self.entry_distance = ttk.Entry(self.frame_distance, textvariable=self.distance_var, validate="focusout", validatecommand=validate_distance)
        self.entry_distance.pack(side="left")
        self.label_distance = ttk.Label(self.frame_distance, text="km")
        self.label_distance.pack(side="left")

        self.frame_event_type = ttk.Frame(self.frame.frame_events)
        self.frame_event_type.grid(column=1, row=self.row)
        self.event_type_var = tk.StringVar()
        self.ferry_origin_var = tk.StringVar()
        self.ferry_destination_var = tk.StringVar()
        self.toll_var = tk.StringVar()

        self.label_distance_to_rest = ttk.Label(self.frame.frame_events, text=None)
        self.label_distance_to_rest.grid(column=2, row=self.row)

        self.label_distance_to_refuel = ttk.Label(self.frame.frame_events, text=None)
        self.label_distance_to_refuel.grid(column=3, row=self.row)

        self.notes_var = tk.StringVar()
        self.update_notes_var()
        update_notes = (self.register(self.update_notes), "%P")
        self.entry_notes = ttk.Entry(self.frame.frame_events, textvariable=self.notes_var, validate="focusout", validatecommand=update_notes)
        self.entry_notes.grid(column=4, row=self.row)

        self.button_delete = ttk.Button(self.frame.frame_events, text="Delete", command=self.delete_event)
        self.button_delete.grid(column=5, row=self.row)

        if is_new:
            self.update_event_type_selection()
        else:
            self.update_event_type_selection(call_event_type_update=False)
            self.event_type_var.set(self.data.event_type)
            if self.data.event_type == "Ferry":
                self.update_ferry_origin_selection(call_origin_update=False)
                self.ferry_origin_var.set(self.data.ferry.origin)
                self.on_ferry_origin_update(self.data.ferry.origin, call_destination_update=False)
                self.ferry_destination_var.set(self.data.ferry.destination)
                self.frame.label_remaining_fuel_var.configure(text=self.plan.remaining_fuel_string)
                self.frame.label_remaining_vigour_var.configure(text=self.plan.remaining_vigour_string)

            elif self.data.event_type == "Toll":
                self.update_toll_selection()
                self.toll_var.set(str(self.data.toll))
                self.on_toll_update(str(self.data.toll))
            else:
                self.on_event_type_non_ferry(self.data.event_type)

    def delete_event(self):
        """Delete this event."""
        self.delete_widgets()
        del self.plan.events[self.row - 1]
        for i, row in enumerate(self.plan.events):
            row.update_row(i + 1)

        if self.data.event_type == "Ferry":
            self.frame.label_duration_var.configure(text=self.plan.duration_string)
            self.frame.label_remaining_vigour_var.configure(text=self.plan.remaining_vigour_string)
            self.frame.label_drive_distance_var.configure(text=self.plan.drive_distance_string)
            self.frame.label_price_var.configure(text=self.plan.price_string)

        elif self.data.event_type == "Toll":
            self.frame.label_price_var.configure(text=self.plan.price_string)

        elif self.data.event_type == "Rest":
            self.frame.label_duration_var.configure(text=self.plan.duration_string)
            self.frame.label_remaining_vigour_var.configure(text=self.plan.remaining_vigour_string)

        elif self.data.event_type == "Refuel":
            self.frame.label_remaining_fuel_var.configure(text=self.plan.remaining_fuel_string)

        saveload.save_trip_plans()

    def delete_widgets(self):
        """Delete the event widgets."""
        for widget in self.frame.frame_events.winfo_children():
            grid = widget.grid_info()
            if "row" in grid and grid["row"] == self.row:
                widget.destroy()

    def update_row(self, row):
        """Update the row data."""
        self.row = row
        self.frame_distance.grid(row=row)
        self.frame_event_type.grid(row=row)
        self.label_distance_to_rest.grid(row=row)
        self.label_distance_to_refuel.grid(row=row)
        self.entry_notes.grid(row=row)
        self.button_delete.grid(row=row)

    def update_event_type_selection(self, index=0, call_event_type_update=True):
        """Update the contents of event type menu."""
        try: self.optionmenu_event_types.destroy()
        except AttributeError: pass

        event_types = ["Rest", "Refuel"]
        for ferry_row in variables.FERRY_CONNECTIONS:
            if ferry_row.data:
                event_types.append("Ferry")
                break

        for toll_row in variables.TOLLS:
            if toll_row.data:
                event_types.append("Toll")
                break

        self.optionmenu_event_types = ttk.OptionMenu(self.frame_event_type, self.event_type_var, event_types[index], *event_types, command=self.on_update_event_type)
        self.optionmenu_event_types.grid(column=0, row=0, columnspan=2)

        if call_event_type_update: self.on_update_event_type(event_types[index])

    def on_update_event_type(self, selection):
        """Change the event based on the type of event selected."""
        if selection == "Ferry":
            self.on_event_type_ferry()
        elif selection == "Toll":
            self.on_event_type_toll()
        else:
            self.on_event_type_non_ferry(selection)

    def on_event_type_ferry(self, call_origin_update=True):
        """Create the ferry optionmenus if ferry was not selected previously."""
        if self.data.event_type != "Ferry":
            self.data.toll = None
            self.update_event_type_data()
            self.update_ferry_origin_selection(call_origin_update)

    def on_event_type_toll(self):
        """Create the toll optionmenu if toll was not selected previously."""
        if self.data.event_type != "Toll":
            self.data.ferry = None
            self.update_event_type_data()
            self.update_toll_selection()

    def on_event_type_non_ferry(self, selection):
        """Delete ferry optionmenus."""
        self.update_event_type_data()
        try:
            self.optionmenu_ferry_origin.destroy()
            self.optionmenu_ferry_destination.destroy()
        except AttributeError:
            pass

        self.data.ferry = None
        self.data.toll = None
        self.frame.label_drive_distance_var.configure(text=self.plan.drive_distance_string)
        self.frame.label_duration_var.configure(text=self.plan.duration_string)
        self.frame.label_price_var.configure(text=self.plan.price_string)
        self.frame.label_remaining_fuel_var.configure(text=self.plan.remaining_fuel_string)
        self.frame.label_remaining_vigour_var.configure(text=self.plan.remaining_vigour_string)
        saveload.save_trips()

    def update_ferry_origin_selection(self, call_origin_update=True):
        """Update the contents of the ferry origin menu."""
        origins = set()
        for row in variables.FERRY_CONNECTIONS:
            if row.data:
                origins.add(row.data.origin)

        origins = sorted(list(origins))
        self.optionmenu_ferry_origin = ttk.OptionMenu(self.frame_event_type, self.ferry_origin_var, origins[0], *origins, command=self.on_ferry_origin_update)
        self.optionmenu_ferry_origin.grid(column=0, row=1)

        if call_origin_update: self.on_ferry_origin_update(origins[0])

    def update_toll_selection(self):
        """Update the contents of the toll menu."""
        tolls = sorted([str(row.data) for row in variables.TOLLS if row.data])
        self.optionmenu_tolls = ttk.OptionMenu(self.frame_event_type, self.toll_var, tolls[0], *tolls, command=self.on_toll_update)
        self.optionmenu_tolls.grid(column=0, row=1)

    def on_ferry_origin_update(self, origin=None, call_destination_update=True):
        """Update the contents of the destination selection menu."""
        if origin is None: origin = self.ferry_origin_var.get()
        if call_destination_update and self.data.ferry and origin == self.data.ferry.origin: return

        try: self.optionmenu_ferry_destination.destroy()
        except AttributeError: pass

        destinations = []
        for row in variables.FERRY_CONNECTIONS:
            if row.data and row.data.origin == origin:
                destinations.append(row.data.destination)

        self.optionmenu_ferry_destination = ttk.OptionMenu(self.frame_event_type, self.ferry_destination_var, destinations[0], *destinations, command=self.on_ferry_destination_update)
        self.optionmenu_ferry_destination.grid(column=1, row=1)

        if call_destination_update: self.on_ferry_destination_update(destinations[0], origin)

    def on_ferry_destination_update(self, destination=None, origin=None):
        """Update the ferry connection based on the origin and destination selected."""
        if destination is None: destination = self.ferry_destination_var.get()
        if origin is None: origin = self.ferry_origin_var.get()
        if self.data.ferry and origin == self.data.ferry.origin and destination == self.data.ferry.destination: return

        for row in variables.FERRY_CONNECTIONS:
            if row.data.origin == origin and row.data.destination == destination:
                self.data.ferry = row.data
                break
        else:
            raise ValueError

        self.frame.label_drive_distance_var.configure(text=self.plan.drive_distance_string)
        self.frame.label_duration_var.configure(text=self.plan.duration_string)
        self.frame.label_price_var.configure(text=self.plan.price_string)
        self.frame.label_remaining_fuel_var.configure(text=self.plan.remaining_fuel_string)
        self.frame.label_remaining_vigour_var.configure(text=self.plan.remaining_vigour_string)
        saveload.save_trip_plans()

    def on_toll_update(self, toll=None):
        """Update the toll selected for the event."""
        if toll is None: toll = self.toll_var.get()

        for row in variables.TOLLS:
            if str(row.data) == toll:
                self.data.toll = row.data
                break
        else:
            raise ValueError

        self.frame.label_drive_distance_var.configure(text=self.plan.drive_distance_string)
        self.frame.label_duration_var.configure(text=self.plan.duration_string)
        self.frame.label_price_var.configure(text=self.plan.price_string)
        self.frame.label_remaining_fuel_var.configure(text=self.plan.remaining_fuel_string)
        self.frame.label_remaining_vigour_var.configure(text=self.plan.remaining_vigour_string)
        saveload.save_trip_plans()

    def update_distance_var(self):
        """Update distance_var from object."""
        self.distance_var.set(str(self.data.distance))

    def update_notes_var(self):
        """Update notes_var from object."""
        self.notes_var.set(self.data.notes)

    def update_distance_data(self):
        """Update distance from var."""
        self.data.distance = int(self.distance_var.get())

    def update_event_type_data(self):
        """Update event type from var."""
        self.data.event_type = self.event_type_var.get()

    def update_notes_data(self):
        """Update notes from var."""
        self.data.notes = self.notes_var.get()

    def validate_distance(self, value):
        """Validate distance given as user input."""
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
        self.frame.label_remaining_fuel_var.configure(text=self.plan.remaining_fuel_string)
        self.frame.label_remaining_vigour_var.configure(text=self.plan.remaining_vigour_string)
        saveload.save_trip_plans()
        return True

    def update_notes(self, value):
        """Validate notes given as user input."""
        self.update_notes_data()
        saveload.save_trip_plans()
        return True

    def update_distance_to_rest(self, vigour):
        """Update the maximum distance to the next mandated rest stop."""
        self.label_distance_to_rest.configure(text=f"{self.data.distance + (vigour * self.plan.truck.distance_per_minute):.0f} km")

    def update_distance_to_refuel(self, fuel):
        """Update the distance until fuel runs out."""
        self.label_distance_to_refuel.configure(text=f"{self.data.distance + (fuel / self.plan.truck.fuel_per_distance):.0f} km")
