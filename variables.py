"""Global variables."""
import os.path

DATA_PATH = os.path.join(os.path.abspath(os.getcwd()), "data")

# Game info.
REST_DURATION = 540 # 9 hours in minutes.
DRIVE_DURATION = 660    # 11 hours in minutes.
RECOVERY_RATE = DRIVE_DURATION / REST_DURATION

# Program data.
REFUELS = []
FUEL_PRICES = []
FERRY_CONNECTIONS = []
TRIPS = {}
TRUCKS = []
TRIP_PLANS = []
TRIP_PLAN_DATA = {}
FINES = []
TOLLS = []
