# Movie Theater Booking

A web version of the ITS 211 movie theater GUI, alongside the original Python files.

## Live website with GitHub Pages

The website is in `docs/index.html`. In the GitHub repository, open **Settings → Pages**, choose **Deploy from a branch**, select **main** and **/docs**, then save. GitHub will show the website address on that page when deployment finishes.

The website lets visitors select Avengers or Spider-Man, one of four showtimes, a seat, and optional snacks. It calculates the food total and saves reservations in the visitor's browser. Reservations do **not** sync across visitors or update `bookings.txt`. That file is a snapshot of bookings from the Python app. The ticket price is not set in the original project, so the total is for food only.

## Python versions

Run `python3 MovieTheaterGUI.py` for the desktop GUI or `python3 MovieTheaterMAIN.py` for the command-line program. The desktop GUI requires Python 3 with Tkinter. The original instructions are in `README.txt`.
