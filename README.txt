MOVIE THEATER BOOKING SYSTEM — ITS 211

PROJECT DESCRIPTION
This program lets a customer choose a movie, showtime, and seat, add optional
snacks and drinks, and save a reservation. It includes a command-line program,
a Tkinter desktop GUI, and a browser version. The total is for food and drinks
only; no ticket price is set. Each reservation contains one seat.

HOW TO RUN
1. Download the GitHub repository and open a terminal in its folder.
2. To run the desktop GUI, enter: python3 MovieTheaterGUI.py
3. To run the command-line version, enter: python3 MovieTheaterMAIN.py
4. For the website, visit:
   https://eloistraub-droid.github.io/ITS-211-Final-Poject/

Python 3 is required. The desktop GUI also requires Tkinter; check it with
python3 -m tkinter. No third-party Python packages are required.

In the GUI, select a movie, showtime, and available seat. Use + and - to add
snacks, then click Confirm reservation. View saved bookings from the button at
the bottom of the window. Python reservations are saved to bookings.txt in the
folder where you run the program. Seats are held only for the current Python
session; saved reservations are not reloaded when the program restarts.
The website saves reservations in each visitor's browser, separately from the
Python booking file.

EXAMPLE INPUT AND OUTPUT (COMMAND-LINE VERSION)
Input: Avengers, 6:00 PM, seat 5, yes to food, Popcorn, quantity 1,
       no more food, no more tickets.

Booking Summary:
Movie: Avengers
Room: 1
Showtime: 6:00 PM
Seat: 5
Popcorn x 1
Total Food Cost: $6.00
Your reservation has been saved successfully!

PROJECT FILES
MovieTheater.py: movies, rooms, showtimes, seats, and food prices.
MovieTheaterBooking.py: booking details, food orders, and file saving.
MovieTheaterMAIN.py: command-line program.
MovieTheaterGUI.py: desktop interface.
docs/index.html: GitHub Pages website.
bookings.txt: created when a Python reservation is saved.

PRESENTATION SLIDES
https://docs.google.com/presentation/d/1-Xt0xsk94OksLxJvsCWV9_q1ejTk4OYjNX62vTT89_o/edit?usp=drivesdk
(A school Google account may be required.)
