# Create a class for the movie theater system
class MovieTheater:

    # init the movie theater attributes
    def __init__(self):

        # Store movies and assigned theater rooms
        self.movies = {"Avengers": 1, "Spider-Man": 2}

        # Store available showtimes
        self.showtimes = ["12:00 PM", "3:00 PM", "6:00 PM", "9:00 PM"]

        # Create 20 available seat numbers
        self.seats = list(range(1, 21))

        # Store reserved seats
        self.booked_seats = {}

        # Store food and drinks with prices
        self.food_menu = {
            "Popcorn": 6.00,
            "Nachos": 5.00,
            "Candy": 4.00,
            "Soda": 3.00,
            "Water": 2.00
        }

    # Create a method to display available movies
    def display_movies(self):

        print("Available Movies:")

        for movie, room in self.movies.items():
            print(f"{movie} - Theater Room {room}")

    # Automatically assign a theater room
    def get_theater_room(self, movie):
        return self.movies[movie]

    # Display available showtimes
    def display_showtimes(self):

        print("Available Showtimes:")

        for time in self.showtimes:
            print(time)

    # Display available seats
    def display_seats(self, room, showtime):

        # Create a unique key for each screening
        key = (room, showtime)

        # Retrieve already reserved seats
        booked = self.booked_seats.get(key, [])

        # Display only available seats
        print("Available Seats:")

        for seat in self.seats:
            if seat not in booked:
                print(seat, end=" ")

        print()

    # Create a method to reserve a seat
    def reserve_seat(self, room, showtime, seat):

        # Check if the seat number is valid
        if seat not in self.seats:
            raise ValueError("Invalid seat number.")

        # Retrieve reserved seats for the screening
        key = (room, showtime)
        booked = self.booked_seats.get(key, [])

        # Prevent double booking
        if seat in booked:
            raise ValueError("This seat is already reserved.")

        # Add the selected seat to the reserved list
        booked.append(seat)

        # Save the reserved seats into the dictionary
        self.booked_seats[key] = booked

    # Create a method to display the food menu
    def display_food_menu(self):

        print("Food and Drinks Menu:")

        # Retrieve both food names and prices
        for food, price in self.food_menu.items():

            # Display prices with two decimal places
            print(f"{food} - ${price:.2f}")

    # Create a method to calculate the total food cost
    def calculate_food_cost(self, food, quantity):

        # Check if the selected food exists
        if food not in self.food_menu:
            raise ValueError("Invalid food selection.")

        # Check if the quantity is positive
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        # Calculate and return the total food cost
        return self.food_menu[food] * quantity





            
