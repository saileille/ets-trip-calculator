"""Initialisation commands."""
import saveload
import variables


def load_data():
    """Load all data."""
    saveload.load_ferry_connections()
    saveload.load_tolls()
    saveload.load_trucks()
    saveload.load_refuels()
    saveload.load_fuel_prices()
    saveload.load_trips()
    saveload.load_trip_plans()
    saveload.load_trip_plan_data()
    saveload.load_fines()


def sort_lists():
    """Sort all lists."""
    variables.FUEL_PRICES.sort(key=lambda row: row.data.country)
    variables.FERRY_CONNECTIONS.sort(key=lambda row: (row.data.origin, row.data.destination))
    variables.TRUCKS.sort(key=lambda row: str(row.data))

    try: variables.TRIP_PLANS.sort(key=lambda plan: plan.price)
    except AttributeError: pass

    for plan in variables.TRIP_PLANS: plan.events.sort(key=lambda row: row.data.distance)
