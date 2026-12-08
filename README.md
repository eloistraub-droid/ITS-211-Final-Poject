# Movie Theater Booking System

## Project description

This ITS 211 project lets a customer choose a movie, showtime, and seat, add optional snacks and drinks, and save a reservation. The repository includes the original Python command-line program, a Tkinter desktop GUI, and a browser version. The total covers food and drinks only; the project does not set a ticket price.

## Code files

- `MovieTheater.py` — movies, rooms, showtimes, seats, and food prices
- `MovieTheaterBooking.py` — booking details, food orders, and text-file saving
- `MovieTheaterMAIN.py` — command-line program
- `MovieTheaterGUI.py` — Tkinter desktop interface
- `docs/index.html` — GitHub Pages website

## How to run

Download or clone this repository, then open a terminal in the project folder. Python 3 is required. The desktop GUI also requires Tkinter.

```bash
python3 MovieTheaterMAIN.py
```

For the desktop GUI, run:

```bash
python3 MovieTheaterGUI.py
```

To use the browser version, visit the [live website](https://eloistraub-droid.github.io/ITS-211-Final-Poject/). Python reservations are appended to `bookings.txt` in the folder where the command-line program runs. Website reservations are stored in the visitor's browser and do not sync across visitors or update the Python booking file. See `README.txt` for the original GUI instructions.

## Example input and output

Example command-line inputs: choose `Avengers`, `6:00 PM`, seat `5`, add one `Popcorn`, and answer `no` when asked to order more food or book another ticket.

```text
Welcome to the Movie Theater!
Enter movie name: Avengers
Your assigned theater room is 1.
Enter showtime: 6:00 PM
Enter seat numbers: 5
Would you like food or drink? (yes/no): yes
Enter food or drink name: Popcorn
Enter quantity: 1
Order another item? (yes/no): no

Booking Summary:
Movie: Avengers
Room: 1
Showtime: 6:00 PM
Seat: 5
Popcorn x 1
Total Food Cost: $6.00
Your reservation has been saved successfully!
```

The full program also displays the available movies, showtimes, seats, and food menu between these prompts.

## Presentation slides

[ITS 211 Final Project presentation](https://docs.google.com/presentation/d/1-Xt0xsk94OksLxJvsCWV9_q1ejTk4OYjNX62vTT89_o/edit?usp=drivesdk) (school Google account access may be required).
