from BookingService import BookingService
from db import connection, cursor

service = BookingService()

cursor.execute("SELECT COUNT(*) FROM Seat")

if cursor.fetchone()[0] == 0:

    for i in range(1, 6):
        cursor.execute(
            "INSERT INTO Seat(seat_number,booked) VALUES(%s,%s)",
            (i, False)
        )

    connection.commit()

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