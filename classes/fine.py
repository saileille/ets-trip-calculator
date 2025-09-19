"""Fine class."""
import variables


class Fine():
    """Stores data about a given fine."""

    def __init__(self, dictionary=None):
        """Initialise object."""
        if dictionary is None:
            dictionary = {
                "name": "",
                "cost": 0,
                "notes": ""
            }

        self.name = dictionary["name"]
        self.cost = dictionary["cost"]
        self.notes = dictionary["notes"]

    def to_dictionary(self):
        """Get a dictionary of the object, ready to be made into JSON."""
        return {
            "name": self.name,
            "cost": self.cost,
            "notes": self.notes
        }

    @staticmethod
    def get_total_fine_cost():
        """Get how much the user has paid in fines in total."""
        cost = 0
        for row in variables.FINES: cost += row.data.cost
        return cost

    @staticmethod
    def get_fine_cost_per_distance():
        """Get how much the user has paid in fines in relation to driven distance."""
        cost = Fine.get_total_fine_cost()
        distance = 0
        for row in variables.TRUCKS:
            distance += row.data.total_distance

        return cost / distance

    @staticmethod
    def get_total_fine_cost_string():
        """Get the total fine cost as a string."""
        return f"Total: {Fine.get_total_fine_cost()} €"

    @staticmethod
    def get_fine_cost_per_distance_string():
        """Get the string for fine cost in relation to distance."""
        return f"{Fine.get_fine_cost_per_distance() * 100:.2f} €/100 km"
