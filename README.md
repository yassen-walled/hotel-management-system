# Hotel Management System

A small console program for managing a hotel, written in Python. It is a first-year university project, so it is simple on purpose.

## Features

- View all rooms with their price and whether they are booked or available
- Book a room by room number
- Check in a guest with a name and an 11-digit phone number
- 5% discount for guests who check in again with the same name
- Check out a room and print the total bill
- View guest information (name and phone number)
- Cancel a booking
- Exit from the menu

The hotel has 5 rooms (101 to 105) with prices from 500 to 1500.

## How to run

You need Python 3 installed. From the project folder, run:

```
python main.py
```

## Menu

```
Welcome to yasmeen hotel 
1.Book a Room
2.View Rooms
3.Check-in
4.Check-out
5.Guest information
6.Cancel Booking
7.Exit
Enter your choice:
```

Type the number of the option you want and follow the prompts.

## Notes

- All data (rooms, bookings, guests) is stored in memory only. Everything is lost when the program closes.
- Input is not fully validated. For example, typing a non-number at a menu prompt will stop the program.
- The discount applies to the next check-out after a repeat guest checks in.
