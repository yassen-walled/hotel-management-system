# Hotel Management System

A small console program for managing a hotel, written in Python. It is a first-year university project, so it is simple on purpose: one file, no external libraries, and all data kept in memory.

## Features

The program opens a numbered menu, and each option does one thing:

1. **Book a Room** - book a room by its number. It answers "Room booked successfully", "Room is already booked", or "Room does not exist".
2. **View Rooms** - print every room with its price and whether it is booked or available.
3. **Check-in** - take a guest's name and phone number. The phone number must be 11 digits. A guest whose name has checked in before gets a 5% discount.
4. **Check-out** - enter a room number, free the room, and print the total bill, with the 5% discount taken off if one was earned at check-in.
5. **Guest information** - print the name and phone number of every guest who has checked in.
6. **Cancel Booking** - free a booked room without printing a bill.
7. **Exit** - close the program.

The hotel has five rooms with fixed prices:

| Room | Price |
| ---- | ----- |
| 101  | 500   |
| 102  | 700   |
| 103  | 1000  |
| 104  | 1200  |
| 105  | 1500  |

## How to run

You need Python 3 installed. The program uses no third-party packages. From the project folder, run:

```
python main.py
```

## Sample run

This is the menu you see when the program starts:

```
Welcome to yassen hotel 
1.Book a Room
2.View Rooms
3.Check-in
4.Check-out
5.Guest information
6.Cancel Booking
7.Exit
Enter your choice:
```

Choosing option 2 before anything is booked prints:

```
101 500 Available
102 700 Available
103 1000 Available
104 1200 Available
105 1500 Available
```

## Known limitations

- The menu and room prompts only accept whole numbers; anything else asks again, and there is no way to cancel out of a prompt except stopping the program.
- The phone number is checked for length only (11 characters), not for digits.
- Check-in does not check that the room was booked, and a returning guest's phone number is not saved again.
- The 5% discount is a single value for the whole session: it applies to the next check-out, whatever room that is, and it is cleared when a different, first-time guest checks in.
- Everything is stored in memory, so bookings and guests are lost when the program closes.
- Room numbers and prices are fixed in the code.
