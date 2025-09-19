"""Conversion class."""
from _tkinter import TclError
import tkinter as tk
import tkinter.ttk as ttk

from classes import plan, truck
from gui_data import trip_event
import saveload
import variables


class TripPlanPage(ttk.Frame):
    """Conversion page class."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)

        self.load_page()

    def load_page(self):
        """Load the page."""
        self.frame_plan_data = ttk.Frame(self)
        self.frame_plan_data.grid(column=1, row=0, sticky=tk.N)
        self.truck_var = tk.StringVar()
        self.plan_var = tk.StringVar()

        self.button_sort_events = ttk.Button(self.frame_plan_data, text="Sort Events", command=self.sort_events)
        self.button_sort_events.grid(column=1, row=1)

        self.button_add_plan = ttk.Button(self.frame_plan_data, text="Add Plan", command=self.add_plan)
        self.button_add_plan.grid(column=0, row=2)
        self.button_delete_plan = ttk.Button(self.frame_plan_data, text="Delete Plan", command=self.delete_plan)
        self.button_delete_plan.grid(column=1, row=2)
        self.update_delete_button_state()

        self.label_time_limit = ttk.Label(self.frame_plan_data, text="Time Limit")
        self.label_time_limit.grid(column=0, row=3)

        self.frame_time_limit = ttk.Frame(self.frame_plan_data)
        self.frame_time_limit.grid(column=1, row=3)
        self.time_limit_hours_var = tk.StringVar()
        self.update_time_limit_hours_var()
        validate_time_limit_hours = (self.register(self.validate_time_limit_hours), "%P")
        self.entry_time_limit_hours = ttk.Entry(self.frame_time_limit, textvariable=self.time_limit_hours_var, validate="focusout", validatecommand=validate_time_limit_hours, width=2)
        self.entry_time_limit_hours.pack(side="left")
        self.label_time_limit_hours = ttk.Label(self.frame_time_limit, text="h")
        self.label_time_limit_hours.pack(side="left")
        self.time_limit_minutes_var = tk.StringVar()
        self.update_time_limit_minutes_var()
        validate_time_limit_minutes = (self.register(self.validate_time_limit_minutes), "%P")
        self.entry_time_limit_minutes = ttk.Entry(self.frame_time_limit, textvariable=self.time_limit_minutes_var, validate="focusout", validatecommand=validate_time_limit_hours, width=2)
        self.entry_time_limit_minutes.pack(side="left")
        self.label_time_limit_minutes = ttk.Label(self.frame_time_limit, text="min")
        self.label_time_limit_minutes.pack(side="left")

        self.label_starting_fuel = ttk.Label(self.frame_plan_data, text="Starting Fuel")
        self.label_starting_fuel.grid(column=0, row=4)

        self.frame_starting_fuel = ttk.Frame(self.frame_plan_data)
        self.frame_starting_fuel.grid(column=1, row=4)
        self.starting_fuel_var = tk.StringVar()
        self.update_starting_fuel_var()
        validate_starting_fuel = (self.register(self.validate_starting_fuel), "%P")
        self.entry_starting_fuel = ttk.Entry(self.frame_starting_fuel, textvariable=self.starting_fuel_var, validate="focusout", validatecommand=validate_starting_fuel, width=4)
        self.entry_starting_fuel.pack(side="left")
        self.label_starting_fuel_unit = ttk.Label(self.frame_starting_fuel, text="l")
        self.label_starting_fuel_unit.pack(side="left")

        self.label_starting_vigour = ttk.Label(self.frame_plan_data, text="Starting Vigour")
        self.label_starting_vigour.grid(column=0, row=5)

        self.frame_starting_vigour = ttk.Frame(self.frame_plan_data)
        self.frame_starting_vigour.grid(column=1, row=5)
        self.vigour_hours_var = tk.StringVar()
        self.update_vigour_hours_var()
        validate_vigour_hours = (self.register(self.validate_vigour_hours), "%P")
        self.entry_vigour_hours = ttk.Entry(self.frame_starting_vigour, textvariable=self.vigour_hours_var, validate="focusout", validatecommand=validate_vigour_hours, width=2)
        self.entry_vigour_hours.pack(side="left")
        self.label_vigour_hours = ttk.Label(self.frame_starting_vigour, text="h")
        self.label_vigour_hours.pack(side="left")
        self.vigour_minutes_var = tk.StringVar()
        self.update_vigour_minutes_var()
        validate_vigour_minutes = (self.register(self.validate_vigour_minutes), "%P")
        self.entry_vigour_minutes = ttk.Entry(self.frame_starting_vigour, textvariable=self.vigour_minutes_var, validate="focusout", validatecommand=validate_vigour_minutes, width=2)
        self.entry_vigour_minutes.pack(side="left")
        self.label_vigour_minutes = ttk.Label(self.frame_starting_vigour, text="min")
        self.label_vigour_minutes.pack(side="left")

    def get_selected_plan(self):
        """Get the selected plan object."""
        select_string = self.plan_var.get()
        index = int(select_string[5:]) - 1
        return variables.TRIP_PLANS[index]

    def update_truck_selection(self, trucks=None):
        """Update the contents of the trucks selection menu."""
        try: self.optionmenu_trucks.destroy()
        except AttributeError: pass

        if trucks is None: trucks = truck.Truck.get_valid_trucks()
        index = 0
        for i, truck_string in enumerate(trucks):
            if truck_string == str(plan.TripPlan.truck):
                index = i
                break

        self.optionmenu_trucks = ttk.OptionMenu(self.frame_plan_data, self.truck_var, trucks[index], *trucks, command=self.on_update_truck)
        self.optionmenu_trucks.grid(column=0, row=0, columnspan=2)
        self.on_update_truck(trucks[index])

    def on_update_truck(self, truck=None):
        """Call this event when selected truck is changed."""
        if truck is None: truck = self.truck_var.get()
        for row in variables.TRUCKS:
            if str(row.data) == truck:
                plan.TripPlan.truck = row.data
                self.calculate_values()
                return

        raise ValueError

    def update_plan_selection(self, select_index=0, create_plan_widgets=False):
        """Update the contents of plan selection menu."""
        try: self.optionmenu_plans.destroy()
        except AttributeError: pass

        if variables.TRIP_PLANS:
            if not hasattr(self, "frame_events"): create_plan_widgets = True

            plans = [f"Plan {i + 1}" for i in range(len(variables.TRIP_PLANS))]
            self.optionmenu_plans = ttk.OptionMenu(self.frame_plan_data, self.plan_var, plans[select_index], *plans, command=self.on_update_plan)
            self.optionmenu_plans.grid(column=0, row=1)
            self.on_update_plan(plans[select_index], create_widgets=create_plan_widgets)
        else:
            self.on_update_plan()

    def on_update_plan(self, selected_plan=None, create_widgets=False):
        """Update the plans page based on the plan that was selected."""
        self.clear_event_frame()
        if not variables.TRIP_PLANS: return

        plan.TripPlan.selected_plan = self.get_selected_plan()

        if create_widgets: self.create_plan_widgets()
        self.repopulate_event_frame(calculate=False)
        self.update_navi_distance_var()
        self.calculate_distance_values()

    def sort_events(self):
        """Sort events of all plans"""
        for plan_object in variables.TRIP_PLANS:
            plan_object.events.sort(key=lambda row: row.data.distance)

        self.clear_event_frame()
        self.repopulate_event_frame()

    def clear_event_frame(self):
        """Clear the event frame from events."""
        children = None
        try: children = self.frame_events.winfo_children()
        except (TclError, AttributeError): return

        for widget in children:
            grid = widget.grid_info()
            if "row" in grid and grid["row"] >= 1:
                widget.destroy()

    def repopulate_event_frame(self, calculate=True):
        """Create event widgets."""
        for i, event in enumerate(plan.TripPlan.selected_plan.events):
            event.row = i + 1
            event.create_row(self, is_new=False)

        if calculate: self.calculate_distance_values()

    def create_plan_widgets(self):
        """Create the plan widgets."""
        self.label_navi_distance = ttk.Label(self.frame_plan_data, text="Navi Distance")
        self.label_navi_distance.grid(column=0, row=6)

        self.frame_navi_distance = ttk.Frame(self.frame_plan_data)
        self.frame_navi_distance.grid(column=1, row=6)
        self.navi_distance_var = tk.StringVar()
        validate_navi_distance = (self.register(self.validate_navi_distance), "%P")
        self.entry_navi_distance = ttk.Entry(self.frame_navi_distance, textvariable=self.navi_distance_var, validate="focusout", validatecommand=validate_navi_distance, width=5)
        self.entry_navi_distance.pack(side="left")
        self.label_navi_distance_unit = ttk.Label(self.frame_navi_distance, text="km")
        self.label_navi_distance_unit.pack(side="left")

        self.label_drive_distance = ttk.Label(self.frame_plan_data, text="Drive Distance")
        self.label_drive_distance.grid(column=0, row=7)

        self.label_drive_distance_var = ttk.Label(self.frame_plan_data, text=None)
        self.label_drive_distance_var.grid(column=1, row=7)

        self.label_duration = ttk.Label(self.frame_plan_data, text="Duration")
        self.label_duration.grid(column=0, row=8)

        self.label_duration_var = ttk.Label(self.frame_plan_data, text=None)
        self.label_duration_var.grid(column=1, row=8)

        self.label_price = ttk.Label(self.frame_plan_data, text="Price")
        self.label_price.grid(column=0, row=9)

        self.label_price_var = ttk.Label(self.frame_plan_data, text=None)
        self.label_price_var.grid(column=1, row=9)

        self.label_remaining_fuel = ttk.Label(self.frame_plan_data, text="Remaining Fuel")
        self.label_remaining_fuel.grid(column=0, row=10)

        self.label_remaining_fuel_var = ttk.Label(self.frame_plan_data, text=None)
        self.label_remaining_fuel_var.grid(column=1, row=10)

        self.label_remaining_vigour = ttk.Label(self.frame_plan_data, text="Remaining Vigour")
        self.label_remaining_vigour.grid(column=0, row=11)

        self.label_remaining_vigour_var = ttk.Label(self.frame_plan_data, text=None)
        self.label_remaining_vigour_var.grid(column=1, row=11)

        self.frame_events = ttk.Frame(self)
        self.frame_events.grid(column=0, row=0, sticky=tk.N)

        self.label_event_distance = ttk.Label(self.frame_events, text="Event Distance")
        self.label_event_distance.grid(column=0, row=0)
        self.label_event_type = ttk.Label(self.frame_events, text="Event Type")
        self.label_event_type.grid(column=1, row=0)
        self.label_distance_to_rest = ttk.Label(self.frame_events, text="Distance to Rest")
        self.label_distance_to_rest.grid(column=2, row=0)
        self.label_distance_to_refuel = ttk.Label(self.frame_events, text="Distance to Refuel")
        self.label_distance_to_refuel.grid(column=3, row=0)
        self.label_notes = ttk.Label(self.frame_events, text="Notes")
        self.label_notes.grid(column=4, row=0)
        self.button_add_event = ttk.Button(self.frame_events, text="Add Event", command=self.add_event)
        self.button_add_event.grid(column=5, row=0)

        self.calculate_values()

    def add_plan(self):
        """Add a new plan."""
        index = len(variables.TRIP_PLANS)
        create_plan_widgets = index == 0

        new_plan = plan.TripPlan()
        variables.TRIP_PLANS.append(new_plan)
        self.update_plan_selection(index, create_plan_widgets)
        self.update_delete_button_state()
        saveload.save_trip_plans()

    def delete_plan(self):
        """Delete the selected plan."""
        index = None
        for i, plan_object in enumerate(variables.TRIP_PLANS):
            if plan_object == plan.TripPlan.selected_plan:
                index = i
                break
        else:
            raise ValueError

        del variables.TRIP_PLANS[index]
        if index >= len(variables.TRIP_PLANS): index -= 1

        self.update_plan_selection(index)
        if not variables.TRIP_PLANS:
            self.update_delete_button_state()
            self.delete_plan_widgets()

        saveload.save_trip_plans()

    def update_delete_button_state(self):
        """Disable delete button if there are no trip plans."""
        if not variables.TRIP_PLANS: self.button_delete_plan.configure(state="disabled")
        else: self.button_delete_plan.configure(state="normal")

    def delete_plan_widgets(self):
        """Delete plan-related widgets."""
        self.label_navi_distance.destroy()
        self.frame_navi_distance.destroy()
        self.label_drive_distance.destroy()
        self.label_drive_distance_var.destroy()
        self.label_duration.destroy()
        self.label_duration_var.destroy()
        self.label_price.destroy()
        self.label_price_var.destroy()
        self.label_remaining_fuel.destroy()
        self.label_remaining_fuel_var.destroy()
        self.label_remaining_vigour.destroy()
        self.label_remaining_vigour_var.destroy()
        self.frame_events.destroy()

    def add_event(self):
        """Add a new event."""
        current_plan = plan.TripPlan.selected_plan
        event = trip_event.TripEventRow(plan.TripEvent(), current_plan, len(current_plan.events) + 1)
        current_plan.events.append(event)
        event.create_row(self)

    def update_time_limit_hours_var(self):
        """Update time_limit_hours_var from TripPlan."""
        self.time_limit_hours_var.set(str(plan.TripPlan.get_time_limit_hours()))

    def update_time_limit_minutes_var(self):
        """Update time_limit_minutes_var from TripPlan."""
        self.time_limit_minutes_var.set(f"{plan.TripPlan.get_time_limit_minutes():0>2}")

    def update_starting_fuel_var(self):
        """Update starting_fuel_var from TripPlan."""
        self.starting_fuel_var.set(str(plan.TripPlan.starting_fuel))

    def update_vigour_hours_var(self):
        """Update vigour_hours_var from TripPlan."""
        self.vigour_hours_var.set(str(plan.TripPlan.get_hours_until_rest()))

    def update_vigour_minutes_var(self):
        """Update vigour_minutes_var from TripPlan."""
        self.vigour_minutes_var.set(f"{plan.TripPlan.get_minutes_until_rest():0>2}")

    def update_navi_distance_var(self):
        """Update navi_distance_var from plan."""
        self.navi_distance_var.set(str(plan.TripPlan.selected_plan.navi_distance))

    def update_time_limit_data(self):
        """Update time_limit from time_limit_hours_var and time_limit_minutes_var."""
        plan.TripPlan.time_limit = int(self.time_limit_hours_var.get()) * 60 + int(self.time_limit_minutes_var.get())

    def update_starting_fuel_data(self):
        """Update starting_fuel from var."""
        plan.TripPlan.starting_fuel = int(self.starting_fuel_var.get())

    def update_starting_vigour_data(self):
        """Update starting_vigour from vigour_hours_var and vigour_minutes_var."""
        plan.TripPlan.starting_vigour = int(self.vigour_hours_var.get()) * 60 + int(self.vigour_minutes_var.get())

    def update_navi_distance_data(self, value=None):
        """Update plan.navi_distance from var."""
        if value is None: value = int(self.navi_distance_var.get())
        plan.TripPlan.selected_plan.navi_distance = value

    def validate_time_limit_hours(self, value):
        """Validate time_limit_hours given as user input."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_time_limit_hours_var()
            return False

        self.update_time_limit_data()
        self.update_time_limit_hours_var()
        saveload.save_trip_plan_data()
        return True

    def validate_time_limit_minutes(self, value):
        """Validate time_limit_minutes given as user input."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0 or int_value > 59: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_time_limit_minutes_var()
            return False

        self.update_starting_time_limit_data()
        self.update_time_limit_minutes_var()
        saveload.save_trip_plan_data()
        return True

    def validate_starting_fuel(self, value):
        """Validate starting_fuel given as user input."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_starting_fuel_var()
            return False

        self.update_starting_fuel_data()
        self.update_starting_fuel_var()

        try: self.label_remaining_fuel_var.configure(text=plan.TripPlan.selected_plan.remaining_fuel_string)
        except (AttributeError, TclError): pass

        self.label_starting_fuel_unit.configure(text=plan.TripPlan.get_starting_fuel_distance_string())
        saveload.save_trip_plan_data()
        return True

    def validate_vigour_hours(self, value):
        """Validate vigour_hours given as user input."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_vigour_hours_var()
            return False

        self.update_starting_vigour_data()
        self.update_vigour_hours_var()

        try: self.label_remaining_vigour_var.configure(text=plan.TripPlan.selected_plan.remaining_vigour_string)
        except (AttributeError, TclError): pass

        self.label_vigour_minutes.configure(text=plan.TripPlan.get_starting_vigour_distance_string())
        saveload.save_trip_plan_data()
        return True

    def validate_vigour_minutes(self, value):
        """Validate vigour_minutes given as user input."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0 or int_value > 59: int_value = None
        except ValueError:
            pass

        if int_value is None:
            self.bell()
            self.update_vigour_minutes_var()
            return False

        self.update_starting_vigour_data()
        self.update_vigour_minutes_var()

        try: self.label_remaining_vigour_var.configure(text=plan.TripPlan.selected_plan.remaining_vigour_string)
        except (AttributeError, TclError): pass

        self.label_vigour_minutes.configure(text=plan.TripPlan.get_starting_vigour_distance_string())
        saveload.save_trip_plan_data()
        return True

    def validate_navi_distance(self, value):
        """Validate navi_distance given as user input."""
        int_value = None
        try:
            int_value = int(value)
            if int_value < 0: int_value = None
        except ValueError:
            pass

        selected_plan = plan.TripPlan.selected_plan
        if int_value is None:
            self.bell()
            self.update_navi_distance_var()
            return False

        self.update_navi_distance_data(int_value)
        self.update_navi_distance_var()

        self.calculate_distance_values(selected_plan)
        saveload.save_trip_plans()
        return True

    def calculate_values(self):
        """Re-calculate everything."""
        self.calculate_distance_values()

        # Concerning all plans.
        self.label_starting_fuel_unit.configure(text=plan.TripPlan.get_starting_fuel_distance_string())
        self.label_vigour_minutes.configure(text=plan.TripPlan.get_starting_vigour_distance_string())

    def calculate_distance_values(self, selected_plan=None):
        """Re-calculate distance-related values."""
        if selected_plan is None: selected_plan = plan.TripPlan.selected_plan

        try: self.label_drive_distance_var.configure(text=selected_plan.drive_distance_string)
        except (AttributeError, TclError): return

        self.label_duration_var.configure(text=selected_plan.duration_string)
        self.label_price_var.configure(text=selected_plan.price_string)
        self.label_remaining_fuel_var.configure(text=selected_plan.remaining_fuel_string)
        self.label_remaining_vigour_var.configure(text=selected_plan.remaining_vigour_string)


class EmptyTripPlanPage(ttk.Frame):
    """Trip plan if there are no trucks or completed trips."""

    def __init__(self, parent):
        """Initialise object."""
        ttk.Frame.__init__(self, parent)

        label_no_data = ttk.Label(self, text="You need at least one truck with at least one trip, and at least one fuel price before you can plan trips.")
        label_no_data.pack()
