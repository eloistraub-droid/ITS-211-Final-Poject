# Import the MovieTheater Class
from MovieTheater import MovieTheater

# Import the Booking Class
from MovieTheaterBooking import Booking

# Create a MovieTheater object
theater = MovieTheater()

# Display a welcome message
print("Welcome to the Movie Theater!")

# Allow customers to book multiple tickets
while True:
    # Display available movies
    theater.display_movies()

    # Ask the customer to select a movie
    movie = input("Enter movie name: ")

    # Repeat until the customer selects a valid movie
    while movie not in theater.movies:
        print("Invalid movie selection.")
        movie = input("Enter movie name: ")

    # Automatically assign a theater room
    room = theater.get_theater_room(movie)

    # Display the assign theater room number
    print(f"Your assigned theater room is {room}.")

    # Display available showtimes
    theater.display_showtimes()

    # Ask the customer to select a showtime
    showtime = input("Enter showtime: ")

    # Repeat until the customer selects a valid showtime
    while showtime not in theater.showtimes: # Using while to keep repeating until true
        print("Invalid showtime selection.")
        showtime = input("Enter showtime: ")

    # Check if the selected screening is sold out
    if len(theater.booked_seats.get((room, showtime), [])) == len(theater.seats):
        print("This showtime is sold out. Please select another screening.")
        continue

    # Display available seats
    theater.display_seats(room, showtime)

    # Ask the customer to select a seat
    # Repeat until the customer enters an integer
    while True:
        try: # Attempts to execute code
            seat = int(input("Enter seat numbers: "))

            # Reserve the selected seat
            theater.reserve_seat(room, showtime, seat)
        
            break

        # Handle invalid input or seat selection
        except ValueError as error: # except: Handles an exception
            print(error)

    # Create a Booking object
    booking = Booking(movie, room, showtime, seat)

    # ----------------------------------------------------------------------------------------

    # Ask the customer about food and drinks
    choice = input("Would you like food or drink? (yes/no): ").lower()

    # Validate the customer's choice
    while choice not in ["yes", "no"]:
        print("Invalid choice. Please enter yes or no.")
        choice = input("Enter yes or no: ").lower()

    # Display the food menu if customer answer yes
    if choice == "yes":
        theater.display_food_menu()

        # Allow multiple food orders
        while True:
            try:
                # Ask customer to select food or drinks
                food = input("Enter food or drink name: ").title() # .title(): Capitalizes the first letter of each word

                # Ask the customer for the quantity
                quantity = int(input("Enter quantity: "))

                # Add the food order to the booking
                booking.add_food_order(theater, food, quantity)

                # Ask if the customer wants another item
                another = input("Order another item? (yes/no): ").lower()

                # Validate the additional order response
                while another not in ["yes", "no"]:
                    print("Invalid choice. Please enter yes or no.")
                    another = input("Order another item? (yes/no): ").lower()

                # Exit the loop if the customer selects no
                if another == "no":
                    break

            # Handle invalid food selections and quantities
            except ValueError as error:
                print(error)

    # Display the customer's booking summary
    print("\nBooking Summary:")
    print(booking)

    # Save the customer's reservation to external file
    booking.save_booking()

    # Display confirmation and thank you messages
    print("Your reservation has been saved successfully!")

    # Ask if the customer wants to book another ticket
    new_ticket = input("\nWould you like to book another ticket? (yes/no): ").lower()

    # Validate the customer's response
    while new_ticket not in ["yes", "no"]:
        print("Invalid choice. Please enter yes or no.")
        new_ticket = input("Enter yes or no: ").lower()

    # Exit the main booking loop if the customer selects no
    if new_ticket == "no":
        break

    # Separate each new reservation
    print("\n" + "-" * 50)
    print("New Ticket Reservation")
    print("-" * 50)

# Display farewell messages after exiting the main loop
print("\nThank you for visiting our Movie Theater!")
print("Enjoy your movie!")
