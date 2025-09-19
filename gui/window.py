"""Main window class."""
import tkinter as tk
import tkinter.ttk as ttk

from classes import truck
from gui import conversion, ferry_connections, fines, fuel_data, refuel, start, tolls, trip_plan, trips, trucks
import initialisation
import variables

class Window(tk.Tk):
    """Window class."""

    def __init__(self, *args, **kwargs):
        """Initialise object."""
        tk.Tk.__init__(self, *args, **kwargs)
        # Adding a title to the window
        self.wm_title("ETS2 Calculator")

        # creating a frame and assigning it to container
        container = ttk.Frame(self)
        # specifying the region where the frame is packed in root
        container.pack(fill="both", expand=True)

        # configuring the location of the container using grid
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        # We will now create a dictionary of frames
        self.frames = {}
        # we'll create the frames themselves later but let's add the components to the dictionary.
        pages = (
            start.StartPage,
            refuel.RefuelPage,
            fuel_data.FuelDataPage,
            ferry_connections.FerryConnectionsPage,
            trips.TripsPage,
            trips.EmptyTripsPage,
            trucks.TruckPage,
            conversion.ConversionPage,
            trip_plan.TripPlanPage,
            trip_plan.EmptyTripPlanPage,
            fines.FinesPage,
            tolls.TollsPage
        )
        for F in pages:
            frame = F(container)

            # the windows class acts as the root window for the frames.
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # Using a method to switch frames
        self.show_frame(start.StartPage)
        self.add_menus()

    def show_frame(self, cont):
        """Show given mainframe."""
        frame = self.frames[cont]
        # raises the current frame to the top
        frame.tkraise()

    def show_refuel_page(self):
        """Show the refuel page."""
        self.show_frame(refuel.RefuelPage)

    def show_fuel_data_page(self):
        """Show the fuel data page."""
        self.frames[fuel_data.FuelDataPage].sort()
        self.show_frame(fuel_data.FuelDataPage)

    def show_ferry_connections_page(self):
        """Show the ferry connections page."""
        self.frames[ferry_connections.FerryConnectionsPage].sort()
        self.show_frame(ferry_connections.FerryConnectionsPage)

    def show_trips_page(self):
        """Show the trips page."""
        trip_page = self.frames[trips.TripsPage]
        for row in variables.TRUCKS:
            if row.data:    # Check if there is at least one complete truck.
                variables.TRUCKS.sort(key=lambda row: str(row.data))
                trip_page.update_truck_selection()
                trip_page.update_ferry_optionmenus()
                trip_page.update_ferry_calculations()
                trip_page.update_ferry_add_buttons()
                self.show_frame(trips.TripsPage)
                break
        else:
            self.show_frame(trips.EmptyTripsPage)

    def show_trucks_page(self):
        """Show the trucks page."""
        self.frames[trucks.TruckPage].sort()
        self.show_frame(trucks.TruckPage)

    def show_conversion_page(self):
        """Show the conversion page."""
        variables.TRUCKS.sort(key=lambda row: str(row.data))
        self.frames[conversion.ConversionPage].load_trucks()
        self.show_frame(conversion.ConversionPage)

    def show_trip_plan_page(self):
        """Show the trip plan page."""
        valid_fuel = False
        for row in variables.FUEL_PRICES:
            if row.data:
                valid_fuel = True
                break

        if truck.Truck.get_valid_trucks() and valid_fuel:
            page = self.frames[trip_plan.TripPlanPage]
            variables.TRUCKS.sort(key=lambda row: str(row.data))
            page.update_truck_selection()

            variables.TRIP_PLANS.sort(key=lambda plan: plan.price)
            variables.FERRY_CONNECTIONS.sort(key=lambda row: (row.data.origin, row.data.destination))
            if variables.TRIP_PLANS:
                for plan in variables.TRIP_PLANS:
                    plan.events.sort(key=lambda row: row.data.distance)

                page.update_plan_selection()
                page.calculate_values()
            self.show_frame(trip_plan.TripPlanPage)
        else:
            self.show_frame(trip_plan.EmptyTripPlanPage)

    def show_fines_page(self):
        """Show the fines page."""
        self.frames[fines.FinesPage].calculate_values()
        self.show_frame(fines.FinesPage)

    def show_tolls_page(self):
        """Show the tolls page."""
        self.show_frame(tolls.TollsPage)

    def add_menus(self):
        """Add top-menus in the program."""
        menubar = tk.Menu(self)
        self.configure(menu=menubar)

        data_menu = tk.Menu(menubar, tearoff=False)
        data_menu.add_command(
            label="Fuel Prices",
            command=self.show_fuel_data_page
        )
        data_menu.add_command(
            label="Ferry Connections",
            command=self.show_ferry_connections_page
        )
        data_menu.add_command(
            label="Tolls",
            command=self.show_tolls_page
        )

        log_menu = tk.Menu(menubar, tearoff=False)
        log_menu.add_command(
            label="Refuelling",
            command=self.show_refuel_page
        )
        log_menu.add_command(
            label="Trips",
            command=self.show_trips_page
        )
        log_menu.add_command(
            label="Fines",
            command=self.show_fines_page
        )

        add_menu = tk.Menu(menubar, tearoff=False)
        add_menu.add_command(
            label="Trucks",
            command=self.show_trucks_page
        )

        calc_menu = tk.Menu(menubar, tearoff=False)
        calc_menu.add_command(
            label="Conversions",
            command=self.show_conversion_page
        )
        calc_menu.add_command(
            label="Trip Plan",
            command=self.show_trip_plan_page
        )

        menubar.add_cascade(
            label="Data",
            menu=data_menu,
            underline=0
        )
        menubar.add_cascade(
            label="Log",
            menu=log_menu,
            underline=0
        )
        menubar.add_cascade(
            label="Add",
            menu=add_menu,
            underline=0
        )
        menubar.add_cascade(
            label="Calculate",
            menu=calc_menu,
            underline=0
        )
