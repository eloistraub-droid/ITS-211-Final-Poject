"""Desktop interface for the original ITS 211 movie theater project."""
import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from MovieTheater import MovieTheater
from MovieTheaterBooking import Booking

BG = '#101522'
PANEL = '#1b2333'
WHITE = '#f4f6fa'
MUTED = '#aebbd0'
GOLD = '#f5c76b'
GREEN = '#25765e'
RED = '#653842'


class MovieTheaterGUI:
    def __init__(self, root):
        self.root = root
        self.theater = MovieTheater()
        self.movie = tk.StringVar(value='Avengers')
        self.showtime = tk.StringVar(value='6:00 PM')
        self.selected_seat = None
        self.quantities = {food: tk.IntVar(value=0) for food in self.theater.food_menu}
        self.status = tk.StringVar(value='Select an available seat to begin.')
        self.root.title('Cinema | Movie Theater Booking')
        self.root.geometry('1000x720')
        self.root.minsize(900, 680)
        self.root.configure(bg=BG)
        self.build_interface()
        self.refresh_seats()

    def label(self, parent, text='', size=12, color=WHITE, bold=False, **kw):
        return tk.Label(parent, text=text, font=('Helvetica', size, 'bold' if bold else 'normal'),
                        fg=color, bg=parent.cget('bg'), **kw)

    def button(self, parent, text, command, bg=PANEL, fg=WHITE, **kw):
        # Classic Tk buttons can ignore background colors on macOS; labels
        # and seat text still identify the booking state.
        return tk.Button(parent, text=text, command=command, bg=bg, fg=fg,
                         activebackground=GOLD, activeforeground=BG,
                         font=('Helvetica', 11, 'bold'), relief='flat', bd=0,
                         highlightthickness=0, cursor='hand2', **kw)

    def build_interface(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill='x', padx=28, pady=(20, 12))
        self.label(header, 'CINEMA / BOOKING DESK', 11, GOLD, True).pack(anchor='w')
        self.label(header, 'Your next movie starts here.', 25, WHITE, True).pack(anchor='w')
        self.label(header, 'Choose a screening, pick a seat and make it a movie night.', 11, MUTED).pack(anchor='w')
        body = tk.Frame(self.root, bg=BG)
        body.pack(fill='both', expand=True, padx=28, pady=(0, 10))
        body.columnconfigure(0, weight=3, uniform='main')
        body.columnconfigure(1, weight=2, uniform='main')
        body.rowconfigure(0, weight=1)
        left = tk.Frame(body, bg=PANEL, padx=20, pady=15)
        left.grid(row=0, column=0, sticky='nsew', padx=(0, 12))
        right = tk.Frame(body, bg=PANEL, padx=20, pady=15)
        right.grid(row=0, column=1, sticky='nsew')
        self.label(left, '01  /  Select your movie', 14, GOLD, True).pack(anchor='w')
        movies = tk.Frame(left, bg=PANEL)
        movies.pack(fill='x', pady=(6, 10))
        for movie in self.theater.movies:
            tk.Radiobutton(movies, text=movie, variable=self.movie, value=movie,
                           command=self.screening_changed, bg=PANEL, fg=WHITE,
                           selectcolor=BG, activebackground=PANEL, activeforeground=WHITE,
                           font=('Helvetica', 12), highlightthickness=0).pack(side='left', padx=(0, 15))
        self.label(left, '02  /  Select a showtime', 14, GOLD, True).pack(anchor='w')
        times = tk.Frame(left, bg=PANEL)
        times.pack(fill='x', pady=(6, 10))
        for time in self.theater.showtimes:
            tk.Radiobutton(times, text=time, variable=self.showtime, value=time,
                           command=self.screening_changed, bg=PANEL, fg=WHITE,
                           selectcolor=BG, activebackground=PANEL, activeforeground=WHITE,
                           font=('Helvetica', 10), highlightthickness=0).pack(side='left')
        self.label(left, '03  /  Choose your seat', 14, GOLD, True).pack(anchor='w')
        self.room_label = self.label(left, '', 11, MUTED)
        self.room_label.pack(anchor='w', pady=(3, 7))
        screen = tk.Label(left, text='S C R E E N', bg='#39475c', fg=WHITE,
                          font=('Helvetica', 10, 'bold'), pady=5)
        screen.pack(fill='x', padx=12, pady=(0, 12))
        seats = tk.Frame(left, bg=PANEL)
        seats.pack(fill='x')
        self.seat_buttons = {}
        for n in self.theater.seats:
            row, col = divmod(n - 1, 5)
            seats.columnconfigure(col, weight=1)
            b = self.button(seats, str(n), lambda n=n: self.choose_seat(n), height=2)
            b.grid(row=row, column=col, sticky='ew', padx=4, pady=4)
            self.seat_buttons[n] = b
        legend = tk.Frame(left, bg=PANEL)
        legend.pack(pady=(10, 3))
        for name, color in [('Available', GREEN), ('Selected', GOLD), ('Reserved (X)', RED)]:
            tk.Label(legend, text='  ', bg=color).pack(side='left', padx=(8, 3))
            self.label(legend, name, 10, MUTED).pack(side='left')
        self.availability = self.label(left, '', 11, MUTED)
        self.availability.pack(pady=4)
        self.label(right, '04  /  Snacks & drinks', 14, GOLD, True).pack(anchor='w')
        self.label(right, 'Optional extras', 10, MUTED).pack(anchor='w', pady=(2, 9))
        for food, price in self.theater.food_menu.items():
            line = tk.Frame(right, bg=PANEL)
            line.pack(fill='x', pady=4)
            self.label(line, food, 12, WHITE, True).pack(side='left')
            self.label(line, f'${price:.2f}', 11, MUTED).pack(side='left', padx=8)
            self.button(line, '+', lambda f=food: self.change_quantity(f, 1), bg='#35445b', width=3).pack(side='right')
            self.label(line, size=12, textvariable=self.quantities[food], width=3).pack(side='right')
            self.button(line, '−', lambda f=food: self.change_quantity(f, -1), bg='#35445b', width=3).pack(side='right')
        tk.Frame(right, bg='#39475c', height=1).pack(fill='x', pady=12)
        self.label(right, '05  /  Booking summary', 14, GOLD, True).pack(anchor='w')
        self.summary = self.label(right, '', 12, WHITE, justify='left', anchor='w')
        self.summary.pack(fill='x', pady=(7, 4))
        self.total = self.label(right, '', 20, GOLD, True)
        self.total.pack(anchor='w', pady=5)
        self.label(right, 'Food total only • Ticket price not set', 10, MUTED).pack(anchor='w')
        self.confirm = self.button(right, 'CONFIRM RESERVATION', self.confirm_booking,
                                   bg=GOLD, fg=BG, pady=10)
        self.confirm.pack(fill='x', pady=(12, 6))
        self.button(right, 'Clear selection', self.reset_order, bg='#35445b', pady=4).pack(fill='x')
        footer = tk.Frame(self.root, bg=BG)
        footer.pack(fill='x', padx=28, pady=(0, 14))
        self.label(footer, size=11, color=MUTED, textvariable=self.status).pack(side='left')
        self.button(footer, 'View saved bookings', self.view_bookings, bg='#35445b', pady=5).pack(side='right')

    def screening_changed(self):
        self.selected_seat = None
        self.status.set('Choose a seat for this screening.')
        self.refresh_seats()

    def refresh_seats(self):
        room = self.theater.get_theater_room(self.movie.get())
        booked = self.theater.booked_seats.get((room, self.showtime.get()), [])
        self.room_label.config(text=f'Theater Room {room}  |  {self.showtime.get()}')
        for seat, button in self.seat_buttons.items():
            reserved = seat in booked
            selected = seat == self.selected_seat
            button.config(text=f'{seat} X' if reserved else f'{seat} ✓' if selected else str(seat),
                          bg=RED if reserved else GOLD if selected else GREEN,
                          fg=BG if selected else WHITE, disabledforeground='#e5c2c6',
                          state='disabled' if reserved else 'normal')
        remaining = len(self.theater.seats) - len(booked)
        self.availability.config(text=f'{remaining} of {len(self.theater.seats)} seats available' if remaining else 'SOLD OUT — choose another screening')
        self.update_summary()

    def choose_seat(self, seat):
        room = self.theater.get_theater_room(self.movie.get())
        if seat in self.theater.booked_seats.get((room, self.showtime.get()), []):
            return
        self.selected_seat = seat
        self.status.set(f'Seat {seat} selected. Confirm when ready.')
        self.refresh_seats()

    def change_quantity(self, food, delta):
        quantity = self.quantities[food]
        quantity.set(max(0, min(99, quantity.get() + delta)))
        self.update_summary()

    def update_summary(self):
        room = self.theater.get_theater_room(self.movie.get())
        self.summary.config(text=f'{self.movie.get()}  |  Room {room}\n{self.showtime.get()}  |  Seat {self.selected_seat or "Not selected"}')
        total = sum(self.theater.calculate_food_cost(food, qty.get())
                    for food, qty in self.quantities.items() if qty.get() > 0)
        self.total.config(text=f'${total:.2f}')
        self.confirm.config(state='normal' if self.selected_seat is not None else 'disabled')

    def reset_order(self):
        self.selected_seat = None
        for quantity in self.quantities.values():
            quantity.set(0)
        self.status.set('Ready for a new reservation.')
        self.refresh_seats()

    def confirm_booking(self):
        """Use the original two classes to validate, reserve and save."""
        if self.selected_seat is None:
            return
        movie, showtime = self.movie.get(), self.showtime.get()
        room = self.theater.get_theater_room(movie)
        seat = self.selected_seat
        try:
            booking = Booking(movie, room, showtime, seat)
            for food, quantity in self.quantities.items():
                if quantity.get() > 0:
                    booking.add_food_order(self.theater, food, quantity.get())
            self.theater.reserve_seat(room, showtime, seat)
            try:
                booking.save_booking()
            except OSError:
                # Undo the in-memory reservation if the file cannot be saved.
                self.theater.booked_seats[(room, showtime)].remove(seat)
                raise
        except (ValueError, OSError) as error:
            messagebox.showerror('Booking not completed', str(error), parent=self.root)
            self.refresh_seats()
            return
        self.reset_order()
        self.status.set(f'Reservation saved for seat {seat}. Ready for another ticket.')
        messagebox.showinfo('Reservation confirmed', str(booking) + '\n\nSaved to bookings.txt. Enjoy your movie!', parent=self.root)

    def view_bookings(self):
        window = tk.Toplevel(self.root, bg=BG)
        window.title('Saved reservations')
        window.geometry('520x480')
        self.label(window, 'Saved reservations', 20, GOLD, True).pack(anchor='w', padx=18, pady=12)
        try:
            content = (Path(__file__).resolve().parent / 'bookings.txt').read_text(encoding='utf-8')
        except FileNotFoundError:
            content = 'No reservations have been saved yet.'
        except OSError as error:
            content = f'Unable to read bookings: {error}'
        frame = tk.Frame(window, bg=BG)
        frame.pack(fill='both', expand=True, padx=18, pady=(0, 18))
        scroll = tk.Scrollbar(frame)
        scroll.pack(side='right', fill='y')
        output = tk.Text(frame, bg=PANEL, fg=WHITE, font=('Courier', 12), padx=12, pady=12, yscrollcommand=scroll.set)
        output.pack(fill='both', expand=True)
        scroll.config(command=output.yview)
        output.insert('1.0', content)
        output.config(state='disabled')


if __name__ == '__main__':
    root = tk.Tk()
    app = MovieTheaterGUI(root)
    root.mainloop()
