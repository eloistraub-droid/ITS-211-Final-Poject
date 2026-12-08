# Create a second class to store customer reservations
class Booking:

    # init the customer's booking information
    def __init__(self, movie, room, showtime, seat):

        # Store the customer's booking information
        self.movie = movie
        self.room = room
        self.showtime = showtime
        self.seat = seat

        # init food orders and total food cost
        self.food_order = {}
        self.food_cost = 0.0

    # Create a method to add food orders
    def add_food_order(self, theater, food, quantity):

        # Calculate the cost using the MovieTheater object
        cost = theater.calculate_food_cost(food, quantity)

        # Add or update the food quantity in the dictionary
        self.food_order[food] = self.food_order.get(food, 0) + quantity

        # Update the total using getter and setter methods
        self.set_food_cost(self.get_food_cost() + cost)

    # Create a getter method to retrieve the total food cost
    def get_food_cost(self):
        return self.food_cost

    # Create a setter method to update the total food cost
    def set_food_cost(self, cost):

        # Prevent negative food costs
        if cost < 0:
            raise ValueError("Food cost cannot be negative.")

        # Update the total food and drink cost
        self.food_cost = cost

    # Create a magic method to return the booking summary
    def __str__(self):

        # Show Booking Information
        summary = f"Movie: {self.movie}\nRoom: {self.room}\nShowtime: {self.showtime}\nSeat: {self.seat}"

        # Loop through the customer's food orders
        for food, quantity in self.food_order.items():

            # Add food names and quantities to the summary
            summary += f"\n{food} x {quantity}"

        # Add the total food cost to the summary
        summary += f"\nTotal Food Cost: ${self.get_food_cost():.2f}"

        # Return the completed booking summary
        return summary

    # Create a method to save customer reservations
    def save_booking(self):

        # Open the external file in append mode
        with open("bookings.txt", "a") as file: # "a" means append mode

            # Write the booking summary into the file
            file.write(str(self))

            # Separate each customer reservation
            file.write("\n" + "_" * 20 + "\n")
