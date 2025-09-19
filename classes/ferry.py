"""Ferry connection class."""
import variables


class FerryConnection():
    """FerryConnection class."""

    def __init__(self, dictionary=None):
        """Initialise object."""
        if dictionary is None:
            dictionary = {
                "origin": "",
                "destination": "",
                "distance": None,
                "total_minutes": None,
                "price": None,
                "notes": ""
            }

        self.origin = dictionary["origin"]
        self.destination = dictionary["destination"]
        self.distance = dictionary["distance"]
        self.total_minutes = dictionary["total_minutes"]
        self.price = dictionary["price"]
        self.notes = dictionary["notes"]

    def __eq__(self, other):
        """Check if this object equals the other."""
        if type(other) is not FerryConnection:
            return False
        return self.__dict__ == other.__dict__

    def __str__(self):
        """Get string of the object."""
        return f"{self.origin} - {self.destination}"

    def __bool__(self):
        """Determine if the ferry connection is valid or not."""
        return (
            self.origin != "" and
            self.destination != "" and
            self.calc_distance is not None and
            self.calc_total_minutes is not None and
            self.calc_price is not None
        )

    @property
    def is_valid_without_mirror(self):
        """Check if the ferry connection is valid without the mirror connection."""
        return (
            self.origin != "" and
            self.destination != "" and
            self.get_real_or_estimate_distance() is not None and
            self.get_real_or_estimate_total_minutes() is not None and
            self.price is not None
        )

    @property
    def hours(self):
        """Get hours."""
        if self.total_minutes is None:
            return None
        return int(self.total_minutes / 60)

    @property
    def minutes(self):
        """Get minutes."""
        if self.total_minutes is None:
            return None
        return self.total_minutes % 60

    @property
    def est_distance(self):
        """Get estimated distance based on other information."""
        if self.distance is not None: return None
        distance = self.mirror_distance()
        if distance is not None: return distance

        return self.estimate_distance()

    @property
    def est_total_minutes(self):
        """Get estimated duration based on other information."""
        if self.total_minutes is not None: return None
        total_minutes = self.mirror_total_minutes()
        if total_minutes is not None: return total_minutes

        return self.estimate_total_minutes()

    @property
    def est_price(self):
        if self.price is not None: return None
        for row in variables.FERRY_CONNECTIONS:
            if row.data.origin == self.destination and row.data.destination == self.origin:
                return row.data.price

        return None

    @property
    def calc_distance(self):
        """Value used as the ferry distance. Real or calculated."""
        if self.distance is not None: return self.distance
        return self.est_distance

    @property
    def calc_total_minutes(self):
        """Value used as the ferry duration. Real or calculated."""
        if self.total_minutes is not None: return self.total_minutes
        return self.est_total_minutes

    @property
    def calc_price(self):
        """Value used as the ferry price. Real or guessed."""
        if self.price is not None: return self.price
        return self.est_price

    @property
    def est_distance_string(self):
        """Get estimated distance as a string."""
        est_distance = self.est_distance
        if est_distance is None:
            return ""
        return f"{est_distance:.0f} km"

    @property
    def est_duration_string(self):
        """Get estimated duration as a string."""
        est_total_minutes = self.est_total_minutes
        if est_total_minutes is None:
            return ""

        return f"{int(est_total_minutes / 60)} h {int(est_total_minutes) % 60} min"

    @property
    def est_price_string(self):
        """Get estimated price as a string."""
        est_price = self.est_price
        if est_price is None:
            return ""

        return f"{est_price} €"

    @property
    def mirror(self):
        """Get the reverse ferry connection, if one exists."""
        for row in variables.FERRY_CONNECTIONS:
            if row.data.origin == self.destination and row.data.destination == self.origin:
                return row

        return None

    def estimate_distance(self):
        """Get estimated distance of the ferry, based on other ferry connections."""
        if self.total_minutes is None: return None
        estimations = []
        for row in variables.FERRY_CONNECTIONS:
            if row.data.total_minutes is not None and row.data.distance is not None:
                estimations.append(self.total_minutes * (row.data.distance / row.data.total_minutes))

        if not estimations:
            return None

        return sum(estimations) / len(estimations)

    def estimate_total_minutes(self):
        """Get estimated total minutes of the ferry, based on other ferry connections."""
        if self.distance is None: return None
        estimations = []
        for row in variables.FERRY_CONNECTIONS:
            if row.data.distance is not None and row.data.total_minutes is not None:
                estimations.append(self.distance * (row.data.total_minutes / row.data.distance))

        if not estimations:
            return None

        return sum(estimations) / len(estimations)

    def mirror_distance(self):
        """Mirror the distance from a ferry connection going the other way."""
        mirror = self.mirror
        if mirror is None: return None
        return mirror.data.get_real_or_estimate_distance()

    def mirror_total_minutes(self):
        """Mirror the total_minutes from a ferry connection going the other way."""
        mirror = self.mirror
        if mirror is None: return None
        return mirror.data.get_real_or_estimate_total_minutes()

    def get_real_or_estimate_distance(self):
        """Get real distance if it exists. Else get the estimate distance."""
        if self.distance is not None: return self.distance
        return self.estimate_distance()

    def get_real_or_estimate_total_minutes(self):
        """Get real total_minutes if it exists. Else get the estimate total_minutes."""
        if self.total_minutes is not None: return self.total_minutes
        return self.estimate_total_minutes()

    def to_dictionary(self):
        """Get a dictionary of the object, ready to be made into JSON."""
        return {
            "origin": self.origin,
            "destination": self.destination,
            "distance": self.distance,
            "total_minutes": self.total_minutes,
            "price": self.price,
            "notes": self.notes
        }
