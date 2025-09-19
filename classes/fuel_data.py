"""Fuel data."""
import variables


class FuelData():
    """FuelData class."""

    def __init__(self, dictionary=None):
        """Initialise object."""
        if dictionary is None:
            dictionary = {
                "country": "",
                "regular_price": None,
                "garage_price": None,
                "notes": ""
            }

        self.country = dictionary["country"]
        self.regular_price = dictionary["regular_price"]
        self.garage_price = dictionary["garage_price"]
        self.notes = dictionary["notes"]

    def __bool__(self):
        """Return True if the country and at least one of the prices have been defined. Otherwise return False."""
        return (
            self.country != "" and
            (self.regular_price is not None or self.garage_price is not None)
        )

    def to_dictionary(self):
        """Get a dictionary of the object, ready to be made into JSON."""
        return {
            "country": self.country,
            "regular_price": self.regular_price,
            "garage_price": self.garage_price,
            "notes": self.notes
        }

    @staticmethod
    def get_average_price():
        """Get the average price of all countries."""
        price = 0
        price_count = 0
        for row in variables.FUEL_PRICES:
            if row.data.regular_price is not None:
                price += row.data.regular_price
                price_count += 1
            if row.data.garage_price is not None:
                price += row.data.garage_price
                price_count += 1

        if price_count == 0: return None
        return price / price_count

    @staticmethod
    def get_average_price_string():
        """Get the average price in a string."""
        price = FuelData.get_average_price()
        if price is None:
            return ""

        return f"{price:.2f} €"
