"""Truck class."""
import copy
import variables


class Truck():
    """Truck class."""

    def __init__(self, dictionary=None):
        """Initialise object."""
        if dictionary is None:
            dictionary = {
                "manufacturer": "",
                "series": "",
                "chassis": "",
                "cabin": "",
                "power": 0,
                "torque": 0,
                "gearbox": "",
                "fuel_tank": 0,
                "notes": ""
            }

        self.manufacturer = dictionary["manufacturer"]
        self.series = dictionary["series"]
        self.chassis = dictionary["chassis"]
        self.cabin = dictionary["cabin"]
        self.power = dictionary["power"]
        self.torque = dictionary["torque"]
        self.gearbox = dictionary["gearbox"]
        self.fuel_tank = dictionary["fuel_tank"]
        self.notes = dictionary["notes"]

    def __str__(self):
        """Get a string representation of the truck object."""
        return f"{self.manufacturer} {self.series} {self.cabin} | {self.chassis} | {self.power_string} | {self.torque_string} | {self.gearbox} | {self.fuel_tank_string}"

    def __bool__(self):
        """Return True if all attributes have been assigned. Otherwise return False."""
        return (
            self.manufacturer != "" and
            self.series != "" and
            self.chassis != "" and
            self.cabin != "" and
            self.gearbox != ""
        )

    def __eq__(self, other):
        """Return True if objects are equal. Otherwise return False."""
        if type(other) is not Truck:
            return False
        return self.__dict__ == other.__dict__

    @property
    def power_string(self):
        """Get the power as a string."""
        if self.power is None:
            return None
        return f"{self.power} hp"

    @property
    def torque_string(self):
        """Get the torque as a string."""
        if self.torque is None:
            return None
        return f"{self.torque} Nm"

    @property
    def fuel_tank_string(self):
        """Get the fuel_tank as a string."""
        if self.fuel_tank is None:
            return None
        return f"{self.fuel_tank} l"

    @property
    def total_distance(self):
        """Return total distance driven with the truck."""
        distance = 0
        string = str(self)
        if string not in variables.TRIPS: return distance

        trips = variables.TRIPS[string]
        for row in trips:
            distance += row.data.distance

        return distance

    @property
    def fuel_consumed(self):
        """Return the amount of fuel the truck has burnt up."""
        fuel = 0
        string = str(self)
        if string not in variables.TRIPS: return fuel

        trips = variables.TRIPS[string]
        for row in trips:
            if row.data.fuel_consumed is not None: fuel += row.data.fuel_consumed

        return fuel

    @property
    def distance_per_minute(self):
        """Get the average speed of the truck (distance per minute)."""
        string = str(self)
        if string not in variables.TRIPS: return None

        trips = variables.TRIPS[string]
        driven_distance = 0
        driven_minutes = 0
        for trip_row in trips:
            driven_distance += trip_row.data.distance
            driven_minutes += trip_row.data.driven_minutes

        if driven_minutes == 0: return None
        return driven_distance / driven_minutes

    @property
    def fuel_per_distance(self):
        """Get the average fuel consumption of the truck."""
        string = str(self)
        if string not in variables.TRIPS: return None

        trips = variables.TRIPS[string]
        driven_distance = 0
        fuel_consumed = 0
        for trip_row in trips:
            if trip_row.data.fuel_consumed is None: continue
            driven_distance += trip_row.data.distance
            fuel_consumed += trip_row.data.fuel_consumed

        if driven_distance == 0: return None
        return fuel_consumed / driven_distance

    @property
    def deterioration_per_distance(self):
        """Get the cost of repairs per distance travelled."""
        trips = variables.TRIPS[str(self)]
        driven_distance = 0
        repair_cost = 0
        for trip_row in trips:
            deterioration = trip_row.data.truck_deterioration
            if deterioration is not None:
                driven_distance += trip_row.data.distance
                repair_cost += deterioration

        return repair_cost / driven_distance

    @property
    def avg_weight_string(self):
        """Get the average weight as a string."""
        string = str(self)
        if string not in variables.TRIPS: return ""

        trips = variables.TRIPS[string]
        weight_and_distance = 0
        distance = 0
        for row in trips:
            weight_and_distance += row.data.weight_and_distance
            distance += row.data.distance

        if distance == 0: return ""
        return f"{int(weight_and_distance / distance)} t"

    @property
    def total_fuel_string(self):
        """Get the total amount of fuel consumed."""
        return f"{self.fuel_consumed:.1f} l"

    @property
    def total_distance_string(self):
        """Get the total distance driven."""
        return f"{self.total_distance} km"

    @property
    def avg_fuel_consumption_string(self):
        """Get the fuel economy."""
        fuel_per_distance = self.fuel_per_distance
        if fuel_per_distance is None: return ""
        return f"{self.fuel_per_distance * 100:.2f} l/100 km"

    @property
    def avg_speed_string(self):
        """Get average speed."""
        distance_per_minute = self.distance_per_minute
        if distance_per_minute is None: return ""
        return f"{self.distance_per_minute * 60:.2f} km/h"

    def to_dictionary(self):
        """Get a dictionary of the object, ready to be made into JSON."""
        return {
            "manufacturer": self.manufacturer,
            "series": self.series,
            "chassis": self.chassis,
            "cabin": self.cabin,
            "power": self.power,
            "torque": self.torque,
            "gearbox": self.gearbox,
            "fuel_tank": self.fuel_tank,
            "notes": self.notes
        }

    def update_trip_data(self, old_truck):
        """Update the truck in trip data."""
        if old_truck not in variables.TRIPS: return

        truck = variables.TRIPS[old_truck]
        del variables.TRIPS[old_truck]
        variables.TRIPS[str(self)] = truck

    @staticmethod
    def get_valid_trucks():
        """Get valid trucks for trip plans."""
        valid_trucks = []
        for truck_row in variables.TRUCKS:
            if str(truck_row.data) in variables.TRIPS:
                for trip_row in variables.TRIPS[str(truck_row.data)]:
                    if trip_row.data:
                        valid_trucks.append(str(truck_row.data))
                        break

        return valid_trucks
