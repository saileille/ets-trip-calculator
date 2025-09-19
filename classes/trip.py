"""Trip class."""
from gui_data import trip_ferry
import variables


class Trip():
    """Stores data about a single trip."""
    selected_truck = None

    def __init__(self, dictionary=None):
        """Initialise object."""
        if dictionary is None:
            dictionary = {
                "origin": "",
                "destination": "",
                "weight": 0,
                "fuel_consumed": None,
                "total_minutes": 0,
                "distance": 0,
                "rest_stops": 0,
                "ferry_connections": [],
                "start_repair_cost": None,
                "end_repair_cost": None,
                "notes": ""
            }

        self.origin = dictionary["origin"]
        self.destination = dictionary["destination"]
        self.weight = dictionary["weight"]
        self.fuel_consumed = dictionary["fuel_consumed"]
        self.total_minutes = dictionary["total_minutes"]
        self.distance = dictionary["distance"]
        self.rest_stops = dictionary["rest_stops"]
        self.start_repair_cost = dictionary["start_repair_cost"]
        self.end_repair_cost = dictionary["end_repair_cost"]
        self.notes = dictionary["notes"]

        self.ferry_connections = []
        for json_ferry in dictionary["ferry_connections"]:
            row = trip_ferry.TripFerry()
            for ferry in variables.FERRY_CONNECTIONS:
                if json_ferry == str(ferry.data):
                    row.ferry = ferry.data
                    self.ferry_connections.append(row)

    def __bool__(self):
        """Return True if the trip data is complete. Otherwise return False."""
        return (
            self.origin != "" and
            self.destination != "" and
            self.weight != 0 and
            self.fuel_consumed is not None and
            self.total_minutes != 0 and
            self.distance != 0 and
            self.start_repair_cost is not None and
            self.end_repair_cost is not None
        )

    @property
    def hours(self):
        """Get the hours from total_minutes."""
        return int(self.total_minutes / 60)

    @property
    def minutes(self):
        """Get the minutes from total_minutes."""
        return self.total_minutes % 60

    @property
    def litres_per_100km(self):
        """Get how many litres of fuel were consumed for every 100 kilometres driven."""
        if self.fuel_consumed is None or self.distance == 0: return None
        return self.fuel_consumed / self.distance * 100

    @property
    def driven_minutes(self):
        """Get time taken driving as minutes."""
        driven_minutes = self.total_minutes - (variables.REST_DURATION * self.rest_stops)
        # Loop to take away the time from all ferry trips.
        for ferry_row in self.ferry_connections:
            driven_minutes -= ferry_row.ferry.calc_total_minutes

        return driven_minutes

    @property
    def avg_speed(self):
        """Get the average speed."""
        driven_minutes = self.driven_minutes
        if not driven_minutes: return None
        return self.distance / driven_minutes * 60

    @property
    def litres_per_100km_string(self):
        """Get string of fuel economy."""
        fuel_economy = self.litres_per_100km
        if fuel_economy is None: return ""

        return f"{fuel_economy:.2f} l/100 km"

    @property
    def avg_speed_string(self):
        """Get string of average speed."""
        avg_speed = self.avg_speed
        if avg_speed is None: return ""

        return f"{avg_speed:.2f} km/h"

    @property
    def weight_and_distance(self):
        """Get weight multiplied by distance."""
        return self.weight * self.distance

    @property
    def truck_deterioration(self):
        """Get the truck deterioration during the trip."""
        start_repair = self.start_repair_cost
        end_repair = self.end_repair_cost

        if start_repair is None or end_repair is None: return None
        return end_repair - start_repair

    def to_dictionary(self):
        """Get a dictionary of the object, ready to be made into JSON."""
        return {
            "origin": self.origin,
            "destination": self.destination,
            "weight": self.weight,
            "fuel_consumed": self.fuel_consumed,
            "total_minutes": self.total_minutes,
            "distance": self.distance,
            "rest_stops": self.rest_stops,
            "ferry_connections": [str(row.ferry) for row in self.ferry_connections],
            "start_repair_cost": self.start_repair_cost,
            "end_repair_cost": self.end_repair_cost,
            "notes": self.notes
        }
