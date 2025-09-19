"""Functions for loading and saving data."""
import copy
import json
import os.path
from pathlib import Path

from classes import ferry, fine, fuel_data, plan, refuel, toll, trip, truck
from gui_data import ferry_row, fine_row, fuel_row, refuel_row, toll_row, trip_row, truck_row
import variables


def load_json(filepath):
    """Load a JSON file."""
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(data, filepath, readable=True):
    """Save JSON to a file."""
    indent=None
    if readable:
        indent=2

    directory = os.path.dirname(filepath)
    Path(directory).mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=indent)


def load_refuels():
    """Load the refuelling data."""
    filepath = os.path.join(variables.DATA_PATH, "refuels.json")
    if not os.path.exists(filepath):
        return

    json_refuels = load_json(filepath)
    variables.REFUELS = [refuel_row.RefuelRow(refuel.RefuelEvent(dictionary)) for dictionary in json_refuels]


def load_fuel_prices():
    """Load the fuel prices."""
    filepath = os.path.join(variables.DATA_PATH, "fuel_prices.json")
    if not os.path.exists(filepath):
        return

    json_fuel_prices = load_json(filepath)
    variables.FUEL_PRICES = [fuel_row.FuelDataRow(fuel_data.FuelData(dictionary)) for dictionary in json_fuel_prices]


def load_ferry_connections():
    """Load the ferry connections."""
    filepath = os.path.join(variables.DATA_PATH, "ferry_connections.json")
    if not os.path.exists(filepath):
        return

    json_ferry_connections = load_json(filepath)
    variables.FERRY_CONNECTIONS = [ferry_row.FerryConnectionRow(ferry.FerryConnection(dictionary)) for dictionary in json_ferry_connections]


def load_trucks():
    """Load the trucks."""
    filepath = os.path.join(variables.DATA_PATH, "trucks.json")
    if not os.path.exists(filepath):
        return

    json_trucks = load_json(filepath)
    variables.TRUCKS = [truck_row.TruckRow(truck.Truck(dictionary)) for dictionary in json_trucks]


def load_trips():
    """Load the trips."""
    variables.TRIPS = {}
    filepath = os.path.join(variables.DATA_PATH, "trips.json")
    if not os.path.exists(filepath):
        return

    json_trips = load_json(filepath)
    for truck, trips in json_trips.items():
        variables.TRIPS[truck] = [trip_row.TripRow(trip.Trip(dictionary)) for dictionary in trips]

def load_trip_plans():
    """Load the trip plans."""
    filepath = os.path.join(variables.DATA_PATH, "trip_plans.json")
    if not os.path.exists(filepath):
        return

    json_plans = load_json(filepath)
    variables.TRIP_PLANS = [plan.TripPlan(dictionary) for dictionary in json_plans]


def load_trip_plan_data():
    """Load the trip plan data."""
    filepath = os.path.join(variables.DATA_PATH, "trip_plan_data.json")
    if not os.path.exists(filepath):
        return

    plan.TripPlan.get_class_attributes(load_json(filepath))


def load_fines():
    """Load the fines."""
    filepath = os.path.join(variables.DATA_PATH, "fines.json")
    if not os.path.exists(filepath):
        return

    json_fines = load_json(filepath)
    variables.FINES = [fine_row.FineRow(fine.Fine(dictionary)) for dictionary in json_fines]


def load_tolls():
    """Load the tolls."""
    filepath = os.path.join(variables.DATA_PATH, "tolls.json")
    if not os.path.exists(filepath):
        return

    json_tolls = load_json(filepath)
    variables.TOLLS = [toll_row.TollRow(toll.Toll(dictionary)) for dictionary in json_tolls]


def save_refuels():
    """Save the refuelling data."""
    filepath = os.path.join(variables.DATA_PATH, "refuels.json")

    json_refuels = [row.data.to_dictionary() for row in variables.REFUELS]
    save_json(json_refuels, filepath)


def save_fuel_prices():
    """Save the fuel prices."""
    filepath = os.path.join(variables.DATA_PATH, "fuel_prices.json")

    json_fuel_prices = [row.data.to_dictionary() for row in variables.FUEL_PRICES]
    save_json(json_fuel_prices, filepath)


def save_ferry_connections():
    """Save the ferry connections."""
    filepath = os.path.join(variables.DATA_PATH, "ferry_connections.json")

    json_ferry_connections = [row.data.to_dictionary() for row in variables.FERRY_CONNECTIONS]
    save_json(json_ferry_connections, filepath)


def save_trucks():
    """Save the trucks."""
    filepath = os.path.join(variables.DATA_PATH, "trucks.json")

    json_trucks = [row.data.to_dictionary() for row in variables.TRUCKS]
    save_json(json_trucks, filepath)


def save_trips():
    """Save the trips."""
    filepath = os.path.join(variables.DATA_PATH, "trips.json")

    json_trips = {}
    for truck, trips in variables.TRIPS.items():
        json_trips[truck] = [row.data.to_dictionary() for row in trips]

    save_json(json_trips, filepath)


def save_trip_plans():
    """Save the trip plans."""
    filepath = os.path.join(variables.DATA_PATH, "trip_plans.json")

    json_plans = [plan.to_dictionary() for plan in variables.TRIP_PLANS]
    save_json(json_plans, filepath)


def save_trip_plan_data():
    """Save the trip plan data."""
    filepath = os.path.join(variables.DATA_PATH, "trip_plan_data.json")
    save_json(plan.TripPlan.class_to_dictionary(), filepath)


def save_fines():
    """Save the fines."""
    filepath = os.path.join(variables.DATA_PATH, "fines.json")

    json_fines = [row.data.to_dictionary() for row in variables.FINES]
    save_json(json_fines, filepath)


def save_tolls():
    """Save the tolls."""
    filepath = os.path.join(variables.DATA_PATH, "tolls.json")

    json_tolls = [row.data.to_dictionary() for row in variables.TOLLS]
    save_json(json_tolls, filepath)
