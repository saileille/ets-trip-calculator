"""Refuel class."""
import variables


class RefuelEvent():
    """Stores data about a single refuelling event."""

    def __init__(self, dictionary=None):
        """Initialise object."""
        if dictionary is None:
            dictionary = {
                "country": "",
                "litres": 0,
                "price": 0,
                "notes": ""
            }

        self.country = dictionary["country"]
        self.litres = dictionary["litres"]
        self.price = dictionary["price"]
        self.notes = dictionary["notes"]

    @property
    def price_per_litre_string(self):
        """Get the price per litre from the refuelling."""
        return f"{self.price / self.litres:.2f} €"

    def to_dictionary(self):
        """Get a dictionary of the object, ready to be made into JSON."""
        return {
            "country": self.country,
            "litres": self.litres,
            "price": self.price,
            "notes": self.notes
        }

    @staticmethod
    def get_average_price():
        """Get the average price of a litre in a refuel."""
        litres = 0
        prices = 0
        for row in variables.REFUELS:
            litres += row.data.litres
            prices += row.data.price

        if litres == 0: return None
        return prices / litres

    @staticmethod
    def get_average_price_string():
        """Get the average price of a litre in a presentable way."""
        price = RefuelEvent.get_average_price()
        if price is None:
            return ""

        return f"{price:.2f} €"
