from Movie import Movie
from Booking import Booking
from db import connection, cursor

class BookingService:

    def __init__(self):

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Movie(
            movie_id INT PRIMARY KEY,
            movie_name VARCHAR(50),
            language VARCHAR(30)
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Seat(
            seat_number INT PRIMARY KEY,
            booked BOOLEAN DEFAULT FALSE
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Booking(
            booking_id INT AUTO_INCREMENT PRIMARY KEY,
            movie_id INT,
            seat_number INT,
            FOREIGN KEY(movie_id) REFERENCES Movie(movie_id),
            FOREIGN KEY(seat_number) REFERENCES Seat(seat_number)
        )
        """)

        connection.commit()

    def add_movie(self):

        movie_id = int(input("Enter Movie ID: "))
        movie_name = input("Enter Movie Name: ")
        language = input("Enter Language: ")

        cursor.execute(
            "INSERT INTO Movie VALUES(%s,%s,%s)",
            (movie_id, movie_name, language)
        )

        connection.commit()

        print("Movie Added Successfully")

    def view_movies(self):

        cursor.execute("SELECT * FROM Movie")

        movies = cursor.fetchall()

        if not movies:
            print("No Movies Found")
            return

        for movie in movies:
            print(movie)

    def view_seats(self):

        cursor.execute("SELECT * FROM Seat")

        seats = cursor.fetchall()

        if not seats:
            print("No Seats Available")
            return

        for seat in seats:
            status = "Booked" if seat[1] else "Available"
            print(seat[0], status)

    def book_seat(self):

        movie_id = int(input("Enter Movie ID: "))
        seat_no = int(input("Enter Seat Number: "))

        cursor.execute(
            "SELECT booked FROM Seat WHERE seat_number=%s",
            (seat_no,)
        )

        seat = cursor.fetchone()

        if seat is None:
            print("Seat Not Found")
            return

        if seat[0]:
            print("Seat Already Booked")
            return

        cursor.execute(
            "UPDATE Seat SET booked=1 WHERE seat_number=%s",
            (seat_no,)
        )

        cursor.execute(
            "INSERT INTO Booking(movie_id,seat_number) VALUES(%s,%s)",
            (movie_id, seat_no)
        )

        connection.commit()

        print("Seat Booked Successfully")

    def cancel_seat(self):

        seat_no = int(input("Enter Seat Number: "))

        cursor.execute(
            "UPDATE Seat SET booked=0 WHERE seat_number=%s",
            (seat_no,)
        )

        cursor.execute(
            "DELETE FROM Booking WHERE seat_number=%s",
            (seat_no,)
        )

        connection.commit()

        print("Booking Cancelled")

    def show_booked_seats(self):

        cursor.execute(
            "SELECT seat_number FROM Seat WHERE booked=1"
        )

        seats = cursor.fetchall()

        if not seats:
            print("No Booked Seats")
            return

        print("Booked Seats")

        for seat in seats:
            print(seat[0])