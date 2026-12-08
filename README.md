# Hotel Management System

A small console program for managing a hotel, written in Python. It is a first-year university project, so it is simple on purpose: one file, no external libraries, and all data kept in memory.

## Features

The program opens a numbered menu, and each option does one thing:

1. **View Rooms** - print every room with its price and whether it is booked or available.
2. **Book a Room** - book a room by its number. It answers "Room booked successfully", "Room is already booked", or "Room does not exist".
3. **Check-in** - take a guest's name and phone number. The phone number must be 11 digits. A guest whose name has checked in before gets an 18% discount.
4. **Check-out** - enter a room number, free the room, and print the total bill with the discount taken off.
5. **Cancel Booking** - free a booked room without printing a bill.
6. **Exit** - close the program.

Rooms and prices are fixed in the code:

| Room | Price |
| ---- | ----- |
| 101  | 300   |
| 105  | 300   |
| 110  | 400   |
| 115  | 500   |
| 120  | 600   |

## How to run

You need Python 3 installed. The program uses no third-party packages. From the project folder, run:

```
python main.py
```

## Sample run

```
Welcome to CRAZY hotel 
1.View Rooms
2.book a Room
3.Check-in
4.Check-out
5.Cancel Booking
6.Exit
Enter your choice (1-6):
```

Choosing option 1 before anything is booked prints:

```
available rooms and their prices:
101 300 Available
105 300 Available
110 400 Available
115 500 Available
120 600 Available
```

## Notes and limitations

- Room numbers and the menu choice are read with a helper that asks again when the input is not a whole number.
- Check-in checks the phone length only (11 characters, not digits), and it does not check that the room exists or is booked.
- The discount is held in one variable in the menu loop, so it applies to the next check-out whatever room that is, and it resets after a bill is printed.
- A returning guest is recognised by name alone.
- Everything is stored in memory, so bookings and guests are lost when the program closes.
