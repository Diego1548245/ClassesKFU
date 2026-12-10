bookings = [(1, 2), (1, 3), (1, 2), (2, 1), (1, 3), (1, 3)]
unique_seats = set()
repeated_seats = set()
for seat in bookings:
    if seat in unique_seats:
        repeated_seats.add(seat)
    else:
        unique_seats.add(seat)
extra_records = len(bookings) - len(unique_seats)
print("Unique seats:", len(unique_seats))
print("Repeated seat IDs:", len(repeated_seats), sorted(repeated_seats))
print("Extra records:", extra_records)