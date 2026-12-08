MOVIE THEATER GUI — ITS 211

1. Extract this ZIP into a new folder (keep your console project separately).
2. Open MovieTheaterGUI.py in your Python IDE and run it.
   Or open Terminal in the extracted folder and run:
   python3 MovieTheaterGUI.py
3. Select a movie, showtime and seat. Add optional snacks with + / -.
4. Confirm the reservation, close the receipt, and book another ticket.
5. View saved bookings using the button in the bottom right.

Requires Python 3 with Tkinter. Check using: python3 -m tkinter
No third-party Python packages are required.

MovieTheater.py: original theater logic.
MovieTheaterBooking.py: original booking logic; file path adjusted to save beside the program.
MovieTheaterGUI.py: new graphical interface and event handlers.
bookings.txt: created automatically after the first successful reservation.

As in the original project, seats remain reserved only during the current session.
Saved reservations remain in the text file after closing the program, but are not reloaded.
The total is the cost of food only, as in the original project. One seat per reservation.
