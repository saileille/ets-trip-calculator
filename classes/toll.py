"""Toll class."""
import variables


class Toll():
    """Toll class."""

    def __init__(self, dictionary=None):
        """Initialise object."""
        if dictionary is None:
            dictionary = {
                "country": "",
                "start_road": "",
                "start_location": "",
                "end_road": "",
                "end_location": "",
                "price": None,
                "notes": ""
            }

        self.country = dictionary["country"]
        self.start_road = dictionary["start_road"]
        self.start_location = dictionary["start_location"]
        self.end_road = dictionary["end_road"]
        self.end_location = dictionary["end_location"]
        self.price = dictionary["price"]
        self.notes = dictionary["notes"]

    def __eq__(self, other):
        """Check if this object equals the other."""
        if type(other) is not Toll:
            return False
        return self.__dict__ == other.__dict__

    def __str__(self):
        """Get string of the object."""
        string = f"[{self.country}] {self.start_road} {self.start_location}"
        if not self.end_road or not self.end_location: return string
        return string + f" - {self.end_road} {self.end_location}"

    def __bool__(self):
        """Determine if the toll is valid or not."""
        return (
            self.country != "" and
            self.start_road != "" and
            self.start_location != "" and
            self.price is not None
        )

    def to_dictionary(self):
        """Get a dictionary of the object, ready to be made into JSON."""
        return self.__dict__
