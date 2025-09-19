"""TripPlan and TripEvent class."""
from _tkinter import TclError

from classes import fine, fuel_data, refuel
from gui_data import trip_event
import variables


class TripPlan():
    """TripPlan class."""
    truck = None
    selected_plan = None
    starting_fuel = 0
    starting_vigour = 0
    time_limit = 0

    def __init__(self, dictionary=None):
        """Initialise object."""
        if dictionary is None:
            dictionary = {
                "navi_distance": 0,
                "events": []
            }

        self.navi_distance = dictionary["navi_distance"]
        self.events = [trip_event.TripEventRow(TripEvent(event), self, i + 1) for i, event in enumerate(dictionary["events"])]

    @property
    def drive_distance(self):
        """Get the drive distance."""
        drive_distance = self.navi_distance
        for row in self.events:
            if row.data.ferry:
                drive_distance -= row.data.ferry.calc_distance

        return drive_distance

    @property
    def duration_total_minutes(self):
        """Get the trip duration in minutes."""
        duration = int(f"{self.drive_distance / TripPlan.truck.distance_per_minute:.0f}")
        for row in self.events:
            duration += row.data.duration

        return duration

    @property
    def price(self):
        """Get the trip cost."""
        fines = fine.Fine.get_fine_cost_per_distance() * self.drive_distance
        repair_cost = TripPlan.truck.deterioration_per_distance * self.drive_distance
        fuel_cost = self.drive_distance * TripPlan.truck.fuel_per_distance * TripPlan.get_fuel_price()
        price = fines + repair_cost + fuel_cost
        for row in self.events:
            price += row.data.price

        return int(f"{price:.0f}")

    @property
    def remaining_fuel(self):
        """Get the remaining fuel."""
        current_fuel = TripPlan.starting_fuel
        previous_event_distance = 0
        for row in self.events:
            previous_event_distance, current_fuel = row.data.update_fuel(current_fuel, previous_event_distance)
            try: row.update_distance_to_refuel(current_fuel) # Update the current event's display.
            except (AttributeError, TclError): pass

        distance_travelled = self.navi_distance - previous_event_distance
        current_fuel -= distance_travelled * TripPlan.truck.fuel_per_distance
        return current_fuel

    @property
    def remaining_vigour(self):
        """Get the remaining vigour."""
        current_vigour = self.starting_vigour
        previous_event_distance = 0
        for row in self.events:
            previous_event_distance, current_vigour = row.data.update_vigour(current_vigour, previous_event_distance)
            try: row.update_distance_to_rest(current_vigour) # Update the current event's display.
            except (AttributeError, TclError): pass

        distance_travelled = self.navi_distance - previous_event_distance
        current_vigour -= distance_travelled / TripPlan.truck.distance_per_minute
        return current_vigour

    @property
    def drive_distance_string(self):
        """Get the drive distance as a string."""
        return f"{self.drive_distance} km"

    @property
    def duration_string(self):
        """Get the duration as a string."""
        total_minutes = int(f"{self.duration_total_minutes:.0f}")
        return f"{int(total_minutes / 60)} h {total_minutes % 60:0>2} min"

    @property
    def price_string(self):
        """Get the price as string."""
        return f"{self.price} €"

    @property
    def remaining_fuel_string(self):
        """Get the remaining fuel as a string."""
        fuel = self.remaining_fuel
        volume = f"{fuel:.0f} l"
        distance = f"{fuel / TripPlan.truck.fuel_per_distance:.0f} km"
        return f"{volume}, {distance}"

    @property
    def remaining_vigour_string(self):
        """Get the remaining vigour as a string."""
        total_time = int(f"{self.remaining_vigour:.0f}")
        time = f"{int(total_time / 60)} h {total_time % 60} min"
        distance = f"{total_time * TripPlan.truck.distance_per_minute:.0f} km"
        return f"{time}, {distance}"

    def to_dictionary(self):
        """Get a dictionary of the object, ready to be made into JSON."""
        return {
            "navi_distance": self.navi_distance,
            "events": [event.data.to_dictionary() for event in self.events]
        }

    @staticmethod
    def get_time_limit_hours():
        """Get the hours from time_limit."""
        return int(TripPlan.time_limit / 60)

    @staticmethod
    def get_time_limit_minutes():
        """Get the minutes from time_limit."""
        return TripPlan.time_limit % 60

    @staticmethod
    def get_hours_until_rest():
        """Get the hours from starting_vigour."""
        return int(TripPlan.starting_vigour / 60)

    @staticmethod
    def get_minutes_until_rest():
        """Get the minutes from starting_vigour."""
        return TripPlan.starting_vigour % 60

    @staticmethod
    def get_starting_fuel_distance():
        """Get the distance player can drive with starting fuel."""
        return TripPlan.starting_fuel / TripPlan.truck.fuel_per_distance

    @staticmethod
    def get_starting_vigour_distance():
        """Get the distance player can drive with starting vigour."""
        return TripPlan.starting_vigour * TripPlan.truck.distance_per_minute

    @staticmethod
    def get_starting_fuel_distance_string():
        """Get the starting fuel distance string."""
        return f"l, {TripPlan.get_starting_fuel_distance():.0f} km"

    @staticmethod
    def get_starting_vigour_distance_string():
        """Get the starting vigour distance string."""
        return f"min, {TripPlan.get_starting_vigour_distance():.0f} km"

    @staticmethod
    def get_fuel_price():
        """Get an average fuel price."""
        price = refuel.RefuelEvent.get_average_price()
        if price is None: price = fuel_data.FuelData.get_average_price()
        return price

    @staticmethod
    def get_class_attributes(dictionary):
        """Get the class attributes from a dictionary."""
        TripPlan.starting_fuel = dictionary["starting_fuel"]
        TripPlan.starting_vigour = dictionary["starting_vigour"]
        TripPlan.time_limit = dictionary["time_limit"]

    @staticmethod
    def class_to_dictionary():
        """Get a dictionary of the class attributes, ready to be made into JSON."""
        return {
            "starting_fuel": TripPlan.starting_fuel,
            "starting_vigour": TripPlan.starting_vigour,
            "time_limit": TripPlan.time_limit
        }


class TripEvent():
    """TripEvent class."""

    def __init__(self, dictionary=None):
        """Initialise object."""
        if dictionary is None:
            dictionary = {
                "distance": 0,
                "event_type": "Rest",
                "ferry": None,
                "toll": None,
                "notes": ""
            }

        self.distance = dictionary["distance"]
        self.event_type = dictionary["event_type"]
        self.notes = dictionary["notes"]

        self.ferry = None
        if dictionary["ferry"] is not None:
            for row in variables.FERRY_CONNECTIONS:
                if str(row.data) == dictionary["ferry"]:
                    self.ferry = row.data
                    break
            else:
                raise ValueError

        self.toll = None
        if dictionary["toll"] is not None:
            for row in variables.TOLLS:
                if str(row.data) == dictionary["toll"]:
                    self.toll = row.data
                    break
            else:
                raise ValueError

    @property
    def duration(self):
        """Return how much time the event takes."""
        if self.event_type == "Rest": return variables.REST_DURATION
        if self.event_type == "Ferry": return self.ferry.calc_total_minutes
        return 0

    @property
    def travel_distance(self):
        """Return how many kilometres the truck travels during the event."""
        if self.event_type == "Ferry": return self.ferry.calc_distance
        return 0

    @property
    def price(self):
        """Return how much the event costs."""
        if self.event_type == "Ferry": return self.ferry.calc_price
        if self.event_type == "Toll": return self.toll.price
        return 0

    def to_dictionary(self):
        """Get a dictionary of the object, ready to be made into JSON."""
        ferry = None
        if self.ferry: ferry = str(self.ferry)

        toll = None
        if self.toll: toll = str(self.toll)
        return {
            "distance": self.distance,
            "event_type": self.event_type,
            "ferry": ferry,
            "toll": toll,
            "notes": self.notes
        }

    def update_fuel(self, fuel, previous_event_distance):
        """Update the fuel in the truck."""
        new_event_distance = self.distance
        if self.event_type == "Refuel":
            fuel = TripPlan.truck.fuel_tank
        else:
            distance_travelled = new_event_distance - previous_event_distance
            fuel -= distance_travelled * TripPlan.truck.fuel_per_distance
            if self.event_type == "Ferry":
                new_event_distance += self.ferry.calc_distance

        return new_event_distance, fuel

    def update_vigour(self, vigour, previous_event_distance):
        """Update the vigour."""
        new_event_distance = self.distance
        distance_travelled = new_event_distance - previous_event_distance
        if self.event_type == "Rest":
            vigour = variables.DRIVE_DURATION
        elif self.event_type == "Ferry":
            vigour -= distance_travelled / TripPlan.truck.distance_per_minute
            vigour += self.ferry.calc_total_minutes * variables.RECOVERY_RATE
            if vigour > variables.DRIVE_DURATION: vigour = variables.DRIVE_DURATION
            new_event_distance += self.ferry.calc_distance
        else:
            vigour -= distance_travelled / TripPlan.truck.distance_per_minute

        return new_event_distance, vigour
