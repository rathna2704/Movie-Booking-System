
# PROJECT 5 — Movie Ticket Booking System
# Create the following classes
# Movie Class

# Attributes:

# movie_id

# movie_name

# language

# Seat Class

# Attributes:

# seat_number

# booked

# Booking Class

# Attributes:

# booking_id

# movie

# seat

# BookingService Class

# Methods:

# add_movie()

# view_movies()

# view_seats()

# book_seat()

# cancel_seat()

# show_booked_seats()

# Requirements

# Do not allow booking an already booked seat.

# Cancelling a seat should make it available again.

# Menu

# Add Movie

# View Movies

# View Seats

# Book Seat

# Cancel Seat

# Show Booked Seats

# Exit

class Movie:
    def __init__(self, movie_id, movie_name, language):
        self.movie_id = movie_id
        self.movie_name = movie_name
        self.language = language


class Seat:
    def __init__(self, seat_number):
        self.seat_number = seat_number
        self.booked = False


class Booking:
    def __init__(self, booking_id, movie, seat):
        self.booking_id = booking_id
        self.movie = movie
        self.seat = seat


class BookingService:
    def __init__(self):
        self.movies = []
        self.seats = []
        self.bookings = []

    def add_movie(self):
        id = int(input("Enter Movie ID: "))
        name = input("Enter Movie Name: ")
        lang = input("Enter Language: ")
        self.movies.append(Movie(id, name, lang))
        print("Movie Added")

    def view_movies(self):
        for movie in self.movies:
            print(movie.movie_id, movie.movie_name, movie.language)

    def view_seats(self):
        for seat in self.seats:
            if seat.booked:
                print(seat.seat_number, "Booked")
            else:
                print(seat.seat_number, "Available")

    def book_seat(self):
        seat_no = int(input("Enter Seat Number: "))
        for seat in self.seats:
            if seat.seat_number == seat_no:
                if seat.booked:
                    print("Seat Already Booked")
                else:
                    seat.booked = True
                    self.bookings.append(
                        Booking(len(self.bookings)+1, "Movie", seat)
                    )
                    print("Seat Booked")
                return
        print("Seat Not Found")

    def cancel_seat(self):
        seat_no = int(input("Enter Seat Number: "))
        for seat in self.seats:
            if seat.seat_number == seat_no:
                if seat.booked:
                    seat.booked = False
                    print("Booking Cancelled")
                else:
                    print("Seat is Already Available")
                return

    def show_booked_seats(self):
        print("Booked Seats:")
        for seat in self.seats:
            if seat.booked:
                print(seat.seat_number)


service = BookingService()

# Create 5 seats
for i in range(1, 6):
    service.seats.append(Seat(i))

while True:
    print("\n1.Add Movie")
    print("2.View Movies")
    print("3.View Seats")
    print("4.Book Seat")
    print("5.Cancel Seat")
    print("6.Show Booked Seats")
    print("7.Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        service.add_movie()

    elif choice == 2:
        service.view_movies()

    elif choice == 3:
        service.view_seats()

    elif choice == 4:
        service.book_seat()

    elif choice == 5:
        service.cancel_seat()

    elif choice == 6:
        service.show_booked_seats()

    elif choice == 7:
        print("Thank You")
        break

    else:
        print("Invalid Choice")